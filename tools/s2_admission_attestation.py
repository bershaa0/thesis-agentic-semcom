"""Verify a custody attestation against a live, durably consumed fold.

No trust root is deployed by this module. The empirical controller stays
disabled until an independently accepted issuer and policy bind one.
"""
from hashlib import file_digest, sha256
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from s2_resource_admission import MAX_METADATA_BYTES, Rejected, closed_json, verify


def authenticate(raw, signature, *, public_key, public_key_sha256, openssl,
                 openssl_sha256):
    if (len(raw) > MAX_METADATA_BYTES or len(signature) != 64
            or len(public_key) > 1024 or sha256(public_key).hexdigest() != public_key_sha256):
        raise Rejected("attestation or issuer identity is invalid")
    executable = Path(openssl)
    if not executable.is_absolute() or executable.resolve() != executable:
        raise Rejected("attestation verifier path is not pinned")
    with executable.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != openssl_sha256:
            raise Rejected("attestation verifier identity changed")
    with TemporaryDirectory(prefix="fd001-attestation-") as directory:
        root = Path(directory)
        for name, value in (("public.pem", public_key), ("receipt", raw), ("signature", signature)):
            (root / name).write_bytes(value)
        result = subprocess.run(
            [executable, "pkeyutl", "-verify", "-pubin", "-rawin", "-inkey", root / "public.pem",
             "-in", root / "receipt", "-sigfile", root / "signature"],
            env={"PATH": "/usr/bin:/bin", "LC_ALL": "C", "OPENSSL_CONF": "/dev/null"},
            capture_output=True, timeout=5, check=False,
        )
    if result.returncode:
        raise Rejected("invalid custody signature")
    return closed_json(raw)


def check_support(raw, limits):
    """Bound each possible emitted row array from the complete frozen family bytes."""
    families = closed_json(raw)
    if families["schema"] != "s2-c-estimator-families-v1":
        raise Rejected("wrong frozen family schema")
    for scope in families["scopes"]:
        for name in ("deployment", "diagnostics"):
            for _, forecast in scope[name]["forecasts"]:
                rows = forecast["row_keys"]
                if type(rows) is not list or len(rows) > limits["rows_per_array_upper"]:
                    raise Rejected("support array exceeds admitted rows")
                for pair in rows:
                    if (type(pair) is not list or len(pair) != 2 or
                            any(type(n) is not int or not 1 <= n < 2**32 for n in pair)):
                        raise Rejected("support pair is outside positive uint32 encoding")
                    # Brackets and comma account for three bytes.
                    if 3 + sum(len(str(n)) for n in pair) > limits["row_pair_encoded_bytes_upper"]:
                        raise Rejected("support pair exceeds admitted encoded width")



def verify_attestation(raw, signature, *, expected_claim, binding, contract, inputs,
                       issuer, observed):
    """Match signed bounds and hashes to the immutable byte snapshot used by the worker.

    The caller must obtain expected_claim from the durable consume ledger and
    snapshot every member inside the authorized custody boundary before calling.
    """
    signed = authenticate(raw, signature, **issuer)
    if (not isinstance(signed, dict) or set(signed) != {"schema", "claim", "proof", "input_sha256"}
            or signed["schema"] != "fd001-v2-consumed-custody-attestation-v1"
            or not isinstance(expected_claim, str)
            or not re.fullmatch(r"(?!0{64})[0-9a-f]{64}", expected_claim)
            or signed["claim"] != expected_claim):
        raise Rejected("attestation does not bind the exact consumed claim")
    proof = signed["proof"]
    admission = verify(proof, binding, contract, **observed)
    expected_sizes = admission.input_sizes
    if type(inputs) is not dict or set(inputs) != set(expected_sizes):
        raise Rejected("incomplete attested input groups")
    hashes = {}
    for group, sizes in expected_sizes.items():
        members = inputs[group]
        if type(members) is not dict or set(members) != set(sizes):
            raise Rejected("incomplete attested input members")
        hashes[group] = {}
        for name, size in sizes.items():
            value = members[name]
            if type(value) is not bytes or len(value) != size:
                raise Rejected("attested input size changed")
            hashes[group][name] = sha256(value).hexdigest()
    if signed["input_sha256"] != hashes:
        raise Rejected("attested complete input bytes changed")
    try:
        check_support(inputs["upstream"]["estimator-families.json"], proof["bounds"]["support"])
    except (ValueError, KeyError, TypeError) as exc:
        raise Rejected("invalid frozen support shape") from exc
    return admission
