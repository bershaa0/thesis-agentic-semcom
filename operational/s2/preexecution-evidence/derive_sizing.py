#!/usr/bin/env python3
"""Derive structural sizing ceilings from aggregate-only metadata, never role payloads.
Output is conditional arithmetic, not an attestation or Stage0 input.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

PIN = "a878fce571c67820046bf37240ed8bc99bae8453d4bf5eced64f55bb959210ec"
LIMIT = 2**32-1
MAX_ROW_PAIR_BYTES = len(f"[{LIMIT},{LIMIT}]")  # both positive engine/cycle IDs are < 2**32
GUEST = 12*2**30
OUTPUT = 32*2**30
ROLES = {"shift": (64,12,8), "test": (32,6,5)}
FILES = ("protected-plan.json","probability-streams.json","replay-evidence.json",
         "diagnostic-evidence.json","reporting-results.json","protected-result.json","worker-telemetry.json")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def parse(raw):
    def pairs(items):
        d = {}
        for k,v in items:
            require(k not in d, "duplicate key")
            d[k]=v
        return d
    return json.loads(raw, object_pairs_hook=pairs)

def integer(v, low, high=None):
    require(type(v) is int and v >= low and (high is None or v <= high), "invalid integer")
    return v

def shape(d, keys):
    require(type(d) is dict and set(d)==set(keys), "unexpected or missing fields")

def derive(pins, role, metadata=None):
    require(role in ROLES, "invalid role")
    groups, monitors, arrays = ROLES[role]
    if metadata is not None:
        shape(metadata, ("schema","role","candidate","source_inventory_sha256","folds"))
        require(metadata["schema"]=="fd001-sizing-aggregate-v2" and metadata["role"]==role, "wrong schema or role")
        require(metadata["candidate"]==pins["integrated_candidate"] and
                metadata["source_inventory_sha256"]==pins["source_inventory_sha256"],
                "aggregate does not bind the exact integrated candidate and source inventory")
        require(type(metadata["folds"]) is list and len(metadata["folds"])==5, "five folds required")
    result=[]
    for i, models in enumerate(pins["historical_models"]):
        model_bytes=sum(v["size"] for v in models.values())
        row={"fold":i,"model_bytes_lower":model_bytes,
             "encoding_only_max_cycles":LIMIT,"encoding_only_sum_cycles":20*LIMIT}
        if metadata is not None:
            f=metadata["folds"][i]
            shape(f, ("fold","max_cycles_upper","sum_cycles_upper","rows_per_array_upper",
                      "row_pair_encoded_bytes_upper","artifact_residual_bytes_upper"))
            require(type(f["fold"]) is int and f["fold"]==i,"fold order")
            m0=integer(f["max_cycles_upper"],1,LIMIT)
            t0=integer(f["sum_cycles_upper"],20,20*LIMIT)
            m=min(m0,t0-19); t=min(t0,20*m)
            r=integer(f["rows_per_array_upper"],0,t); w=integer(f["row_pair_encoded_bytes_upper"],0,MAX_ROW_PAIR_BYTES)
            require((r==0 and w==0) or (r>=5 and 5<=w<=MAX_ROW_PAIR_BYTES),
                    "support row count or canonical [engine,cycle] width exceeds source-derived limits")
            h=f["artifact_residual_bytes_upper"]; shape(h,FILES)
            b={k:integer(v,1) for k,v in h.items()}
            slots=monitors*t; length=1+r*(w+1) if r else 0
            b["diagnostic-evidence.json"]+=arrays*slots*length
            b["reporting-results.json"]+=slots*length
            total=sum(b.values())
            row.update(max_cycles_upper=m,sum_cycles_upper=t,trace_cycles_upper=groups*t,
                       monitor_slots_upper=slots,array_bytes_upper=length,artifact_bytes_upper=b,
                       output_bytes_upper=total,
                       partial_named_byte_budget=total+model_bytes,
                       guest_partial_budget_bytes=GUEST-total-model_bytes,
                       nominal_disk_budget_bytes=OUTPUT-(OUTPUT+4)//5-total)
        result.append(row)
    return {"schema":"fd001-sizing-conditional-v2","role":role,
            "candidate":pins["integrated_candidate"],"source_inventory_sha256":pins["source_inventory_sha256"],
            "source_limits":{"engines_per_role":20,"max_cycle_or_engine_id_exclusive":2**32,
                             "max_canonical_row_pair_bytes":MAX_ROW_PAIR_BYTES,
                             "support_rows_upper_must_not_exceed_sum_cycles":True},
            "status":"CONDITIONAL_ONLY" if metadata is not None else "MISSING_AGGREGATE",
            "stage0_ready":False,"folds":result,
            "missing":["independent aggregate authentication","remaining input sizes","runtime/platform/base binding",
                       "disk geometry and phase overhead","guest and host memory remainder","runtime bound"]+
                      ([] if metadata is not None else ["trajectory/support/residual bounds"])}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--role",choices=ROLES,required=True)
    p.add_argument("--aggregate-stdin",action="store_true")
    args=p.parse_args()
    raw=Path(__file__).with_name("source-pins.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest()==PIN,"source pin mismatch")
    metadata=None
    if args.aggregate_stdin:
        incoming=sys.stdin.buffer.read(65537)
        require(len(incoming)<=65536,"aggregate exceeds size limit")
        metadata=parse(incoming)
        require(metadata is not None,"aggregate required")
    result=derive(parse(raw),args.role,metadata)
    if metadata is not None:
        result["aggregate_input_sha256"]=hashlib.sha256(incoming).hexdigest()
    print(json.dumps(result,sort_keys=True))
    return 2  # Never signals Stage0 acceptance.
if __name__=="__main__":
    try: sys.exit(main())
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print("REJECTED: "+str(exc),file=sys.stderr);sys.exit(1)
