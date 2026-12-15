import copy
import json
import unittest
from pathlib import Path
import derive_sizing as d

PINS=json.loads(Path(__file__).with_name("source-pins.json").read_bytes())
def fixture(role):
    return {"schema":"fd001-sizing-aggregate-v2","role":role,
        "candidate":PINS["integrated_candidate"],
        "source_inventory_sha256":PINS["source_inventory_sha256"],
        "folds":[{"fold":i,"max_cycles_upper":100,"sum_cycles_upper":40,
         "rows_per_array_upper":5,"row_pair_encoded_bytes_upper":8,
         "artifact_residual_bytes_upper":{k:100 for k in d.FILES}} for i in range(5)]}
class Tests(unittest.TestCase):
    def test_missing(self):
        for role in d.ROLES:
            x=d.derive(PINS,role)
            self.assertEqual(x["status"],"MISSING_AGGREGATE")
            self.assertFalse(x["stage0_ready"])
            self.assertEqual([f["model_bytes_lower"] for f in x["folds"]],[66494,66182,66487,65891,66264])
    def test_arithmetic(self):
        for role,g,m,a in (("shift",64,12,8),("test",32,6,5)):
            x=d.derive(PINS,role,fixture(role))["folds"][0]
            self.assertEqual(x["max_cycles_upper"],21)
            self.assertEqual(x["sum_cycles_upper"],40)
            self.assertEqual(x["trace_cycles_upper"],g*40)
            self.assertEqual(x["output_bytes_upper"],700+(a+1)*m*40*46)
    def test_zero_support(self):
        x=fixture("shift")
        for f in x["folds"]: f.update(rows_per_array_upper=0,row_pair_encoded_bytes_upper=0)
        self.assertEqual(d.derive(PINS,"shift",x)["folds"][0]["output_bytes_upper"],700)
    def test_reject(self):
        for key,value in (("fold",True),("max_cycles_upper",0),("sum_cycles_upper",19),
                          ("rows_per_array_upper",1),("row_pair_encoded_bytes_upper",False),
                          ("payload","not permitted")):
            x=fixture("shift");x["folds"][0][key]=value
            with self.assertRaises(ValueError):d.derive(PINS,"shift",x)

    def test_source_derived_row_width_and_count(self):
        x=fixture("shift")
        for f in x["folds"]:
            f.update(max_cycles_upper=40,sum_cycles_upper=40,
                     rows_per_array_upper=40,row_pair_encoded_bytes_upper=d.MAX_ROW_PAIR_BYTES)
        row=d.derive(PINS,"shift",x)["folds"][0]
        self.assertEqual(d.MAX_ROW_PAIR_BYTES,23)
        self.assertEqual(row["array_bytes_upper"],1+40*(23+1))
        self.assertTrue(d.derive(PINS,"shift",x)["source_limits"]["support_rows_upper_must_not_exceed_sum_cycles"])

    def test_reject_structural_overruns(self):
        for key,value in (("rows_per_array_upper",41),("row_pair_encoded_bytes_upper",24)):
            x=fixture("shift");x["folds"][0][key]=value
            with self.assertRaises(ValueError):d.derive(PINS,"shift",x)

    def test_reject_candidate_binding_mismatch(self):
        for key in ("candidate","source_inventory_sha256"):
            x=fixture("shift");x[key]="0"*64
            with self.assertRaises(ValueError):d.derive(PINS,"shift",x)

    def test_role_mismatch(self):
        with self.assertRaises(ValueError):d.derive(PINS,"test",fixture("shift"))
    def test_duplicate(self):
        with self.assertRaises(ValueError):d.parse('{"a":1,"a":2}')
    def test_no_acceptance(self):
        self.assertFalse(d.derive(PINS,"shift",fixture("shift"))["stage0_ready"])
if __name__=="__main__":unittest.main()
