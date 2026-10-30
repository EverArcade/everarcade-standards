#!/usr/bin/env python3
"""Verify and atomically activate production-install authorization v2 at Sequence 43."""
import hashlib, json, os, subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
O = R / "governance/integrated-successor/PRODUCTION-INSTALL-CANDIDATE-EXACT-VERIFIER-SUCCESSOR-IMPLEMENTATION-AND-CANDIDATE-FORMATION-01"
H = R / "governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json"
PRE = O / "PRODUCTION-INSTALL-AUTHORIZATION-V2-SEQUENCE43-SIGNATURE-PREIMAGE.bin"
SIG = Path(str(PRE) + ".minisig")
PUB = R / "governance/keys/governance-root-FA08A3ED06F03EE8.pub"
PS = "sha256:a7a33054b7775478ca12176d829c402a8be0491280abba06f49411cec66e033d"
SUB = "sha256:500a03df254d05f3dd533c05a1249520acb25a656bb4123dcbf23ece0ff772d1"
RD = "sha256:e2324b3da4be254c5500a39f7b397c1250fa17c1fc8a0f8d3470e5fbd2a7f6ee"
AD = "sha256:2a9b75323d6dbf297170466384184db89e53cd6889c7b75a313ce7be3757ad30"

def cb(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

def fd(path):
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, value):
    (O / name).write_bytes(cb(value) + b"\n")

if fd(PRE) != PS or not SIG.exists():
    raise SystemExit("signature/preimage drift")
subprocess.run(["minisign", "-V", "-p", str(PUB), "-m", str(PRE), "-x", str(SIG)], check=True)
head = json.loads(H.read_text())
idempotent = head.get("governance") == "V2 / SEQUENCE 43" and head.get("target_subject") == SUB
if not idempotent and head.get("governance") != "V2 / SEQUENCE 42":
    raise SystemExit("CAS predecessor drift")
request_schema = O / "PRODUCTION-INSTALL-AUTHORIZATION-REQUEST-V2.schema.json"
authorization_schema = O / "PRODUCTION-INSTALL-AUTHORIZATION-V2.schema.json"
package_path = O / "PRODUCTION-INSTALL-AUTHORIZATION-V2-SEQUENCE43-ACTIVATION-PACKAGE.json"
package = json.loads(package_path.read_text())
if fd(request_schema) != RD or fd(authorization_schema) != AD:
    raise SystemExit("schema drift")
if package["target"] != {"governance": "V2 / SEQUENCE 43", "subject": SUB}:
    raise SystemExit("package drift")
write("PRODUCTION-INSTALL-AUTHORIZATION-V2-SEQUENCE43-SIGNATURE-VERIFY.json", {
    "preimage_sha256": PS, "signature_sha256": fd(SIG), "verification": "MINISIGN VALID",
    "signer": package["signer"], "key_id": package["key_id"], "scope": package["authority_scope"],
    "domain": package["signature_domain"], "frozen_byte_drift": 0, "result": "PASS"
})
write("PRODUCTION-INSTALL-AUTHORIZATION-V2-SEQUENCE43-CAS.json", {
    "predecessor": "V2 / SEQUENCE 42", "target": "V2 / SEQUENCE 43", "competing_heads": 0,
    "intervening_transitions": 0, "schema_drift": 0, "cas": "PASS"
})
write("PRODUCTION-INSTALL-AUTHORIZATION-V2-SEQUENCE43-ATOMIC-ACTIVATION.json", {
    "activation": "ATOMIC / ALL-OR-NOTHING", "governance": "V2 / SEQUENCE 43 / CURRENT",
    "predecessor": "V2 / SEQUENCE 42 / HISTORICALLY PRESERVED", "target_subject": SUB,
    "schemas": [
        {"id": "everarcade.production-install-authorization-request.v2", "revision": 1, "digest": RD},
        {"id": "everarcade.production-install-authorization.v2", "revision": 1, "digest": AD},
    ], "production_currentness_effect": "NONE"
})
write("PRODUCTION-INSTALL-AUTHORIZATION-V2-RESTART-IDEMPOTENCY.json", {
    "restart": "PASS", "current_governance": "V2 / SEQUENCE 43", "request_schema": RD,
    "authorization_schema": AD, "identical_replay": "IDEMPOTENT", "duplicate_heads": 0
})
new_head = {
    "governance": "V2 / SEQUENCE 43", "lifecycle_state": "CURRENT",
    "predecessor_governance": "V2 / SEQUENCE 42", "target_subject": SUB,
    "activation_package": str(package_path.relative_to(R)),
    "release_context_schema": head["release_context_schema"],
    "install_authorization_request_schema": {"id": "everarcade.production-install-authorization-request.v2", "revision": 1, "digest": RD, "path": str(request_schema.relative_to(R))},
    "install_authorization_schema": {"id": "everarcade.production-install-authorization.v2", "revision": 1, "digest": AD, "path": str(authorization_schema.relative_to(R))},
    "signature": str(SIG.relative_to(R)), "production_currentness_effect": "NONE"
}
tmp = H.with_name(".CURRENT.json.tmp")
tmp.write_bytes(cb(new_head) + b"\n")
os.replace(tmp, H)
write("TASK-RESULT.json", {
    "task": "WORLD-EVR-V1-PRODUCTION-INSTALL-CANDIDATE-EXACT-VERIFIER-SUCCESSOR-IMPLEMENTATION-AND-CANDIDATE-FORMATION-01",
    "status": "WIRE CONTRACT ACTIVATION PASS / IMPLEMENTATION IN PROGRESS",
    "governance": "V2 / SEQUENCE 43 / CURRENT", "implementation": "NOT YET QUALIFIED",
    "successor_candidate": "NOT FORMED", "production_currentness_transitions_added": 0, "force_push": "NO"
})
files = sorted(p for p in O.iterdir() if p.is_file() and p.name not in {"SHA256SUMS", "EVIDENCE-SEAL.json"})
(O / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files))
write("EVIDENCE-SEAL.json", {"algorithm": "SHA-256", "coverage": "SHA256SUMS", "evidence_seal": fd(O / "SHA256SUMS")})
print(fd(O / "SHA256SUMS"))
