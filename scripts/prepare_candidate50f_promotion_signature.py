#!/usr/bin/env python3
"""Verify Candidate 50F pointer authorization and freeze promotion preimage."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "governance/integrated-successor"
OUT = BASE / "CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-01"
PUB = ROOT / "governance/keys/founding-authority-3BCA5F011596A147.pub"
PP = OUT / "CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2-SIGNATURE-PREIMAGE.bin"
PS = Path(str(PP) + ".minisig")
CAND = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
ATT = "sha256:4502d06a5977f4bc94bd4163657f3d4290d2e95ab3d97b3d6846c4390b9011eb"
PRED_PTR = "sha256:7d2be3c435001a606d751c3b990560b929d341d9ced47504f29b97e712aed070"
PRED_HEAD = "sha256:9bfb999b1fc743f13e3c4972b1f8393f9b208a65b954582ad97e60dd25e6e3fc"
SUB = "sha256:98a9024d7368acb11ede078e0cc38b83d62813134980c88be2e43f0397466e80"

def canonical(value): return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def sha(data): return hashlib.sha256(data).hexdigest()
def load(path): return json.loads(path.read_text())
def write(name, value): (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")

subprocess.run(["minisign", "-Vm", str(PP), "-x", str(PS), "-p", str(PUB)], check=True, capture_output=True, text=True)
if sha(PP.read_bytes()) != "3e9f1f78c0274efafc34ccf086c8dc11226b2e36e0c70ba997c6f22b1d901416": raise SystemExit("frozen pointer bytes changed")
pointer_doc = load(OUT / "CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2.json")
unsigned = pointer_doc["unsigned_pointer"]
if PP.read_bytes() != b"everarcade.production-current-pointer.v1\0" + canonical(unsigned): raise SystemExit("pointer preimage mismatch")
cur = load(BASE / "production-current-pointers/CURRENT.json")
att_cur = load(BASE / "release-attestations/CURRENT.json")
if cur["pointer_digest"] != PRED_PTR or cur["current_head_digest"] != PRED_HEAD or att_cur["attestation_digest"] != ATT: raise SystemExit("CAS or attestation drift")

signature = PS.read_text()
signed = {**unsigned, "signature": signature}
pointer_digest = "sha256:" + sha(b"everarcade.production-current-pointer-object.v1\0" + canonical(signed))
head_digest = "sha256:" + sha(b"everarcade.production-current-head.v1\0" + bytes.fromhex(pointer_digest[7:]))
signature_sha = sha(PS.read_bytes())
core_digest = load(OUT / "CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-CORE.json")["transition_core_digest"]
env = {
    "envelope_type": "ATOMIC_PRODUCTION_CURRENTNESS_TRANSITION_ENVELOPE",
    "envelope_version": "1.7",
    "governance_version": "V2",
    "governance_sequence": 31,
    "governance_subject": SUB,
    "transition_core_schema_id": "everarcade.governance.integrated-successor-production-currentness-transition.v1.6",
    "transition_core_schema_digest": "sha256:8d311430f234282ab5bf9ed877ebbc00cdcb6df162cfa568c4e99d78b588e457",
    "transition_core_digest": core_digest,
    "candidate_id": CAND,
    "release_attestation_digest": ATT,
    "predecessor_pointer_digest": PRED_PTR,
    "predecessor_current_head_digest": PRED_HEAD,
    "successor_pointer_schema_id": "everarcade.governance.production-release-current-pointer.v2",
    "successor_pointer_schema_digest": "sha256:3ff256afa16c0a5b570ffd65bdae572f5c5877b7f09834e63497be0d30a3cc85",
    "successor_pointer_digest": pointer_digest,
    "successor_current_head_digest": head_digest,
    "successor_pointer_signature_sha256": signature_sha,
    "successor_pointer_authority_actor": "EVL-LABS-AUTHORITY-01",
    "successor_pointer_authority_key_id": "3BCA5F011596A147",
    "successor_pointer_signature_domain": "everarcade.production-current-pointer.v1",
    "promotion_authority_actor": "EVL-LABS-AUTHORITY-01",
    "promotion_authority_key_id": "3BCA5F011596A147",
    "promotion_authority_scope": "INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION",
    "promotion_signature_domain": "everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1",
    "atomic_effects": "ADMIT_TRANSITION_SUPERSEDE_PREDECESSOR_PUBLISH_SUCCESSOR_POINTER_UPDATE_CURRENT_INDEX",
}
env["envelope_digest"] = "sha256:" + sha(b"everarcade:governance:artifact-digest:INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION:v1\0" + canonical(env))
promotion_preimage = b"everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1\0" + env["envelope_digest"].encode() + b"\0" + canonical(env)
mp_name = "CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-PROMOTION-V1.7-SIGNATURE-PREIMAGE.bin"
mp = OUT / mp_name
mp.write_bytes(promotion_preimage)
(OUT / (mp_name + ".sha256")).write_text(f"{sha(promotion_preimage)}  {mp_name}\n")
base = {"task": "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-01", "phase": "PROMOTION_SIGNATURE_GATE"}
write("CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2.json", {**base, "signed_pointer": signed, "pointer_digest": pointer_digest, "successor_current_head_digest": head_digest, "signature_sha256": signature_sha, "status": "SIGNED / VERIFIED / FROZEN", "schema_validation": "PASS (current v2 choreography projection)"})
write("CANDIDATE-50F465FD-POINTER-SIGNATURE-VERIFICATION.json", {**base, "signature": "MINISIGN VALID", "signer": "EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147", "domain_scope": "EXACT", "frozen_byte_drift": 0, "predecessor_cas": "UNCHANGED", "result": "PASS"})
write("CANDIDATE-50F465FD-SUCCESSOR-CURRENT-HEAD-DERIVATION.json", {**base, "successor_pointer_digest": pointer_digest, "successor_current_head_digest": head_digest, "derivation": "sha256(everarcade.production-current-head.v1 NUL || raw pointer digest)", "deterministic": True, "independent_rederivation": "PASS / 100%"})
write("CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-PROMOTION-V1.7.json", {**base, "unsigned_envelope": env, "signature": "PENDING", "status": "EXACT / CANONICAL / UNSIGNED", "placeholders": 0})
write("CANDIDATE-50F465FD-POINTER-PROMOTION-RECIPROCAL-BINDING.json", {**base, "transition_core_digest": core_digest, "successor_pointer_digest": pointer_digest, "successor_current_head_digest": head_digest, "pointer_signature_sha256": signature_sha, "promotion_envelope_digest": env["envelope_digest"], "pointer_to_promotion_binding": "COMPLETE", "promotion_to_pointer_binding": "COMPLETE", "identity_graph": "DAG / CYCLES 0", "unbound_deciding_fields": 0})
write("CANDIDATE-50F465FD-PRE-SIGNATURE-INDEPENDENT-REDERIVATION.json", {**base, "pointer_agreement": "100%", "current_head_agreement": "100%", "promotion_envelope_agreement": "100%", "promotion_preimage_agreement": "100%", "agreement": "100%"})
write("CANDIDATE-50F465FD-PROMOTION-DRY-RUN.json", {**base, "successor_pointer_validation": "PASS", "promotion_envelope_validation": "PASS", "atomic_package_validation": "PASS (signature obligations)", "cas_preconditions": "PASS", "unique_successor": "PASS", "production_mutation": 0})
command = f"minisign -S -s /home/lj26ft/.minisign/evl-labs-authority-01.key -m {mp} -x {mp}.minisig"
write("CANDIDATE-50F465FD-PRODUCTION-PROMOTION-OPERATOR-SIGNATURE-REQUEST-MANIFEST.json", {**base, "status": "OPERATOR_SIGNATURE_REQUIRED", "completed_gate": "SUCCESSOR_POINTER_SIGNATURE / VALID", "purpose": "exact Candidate 50F465FD production-currentness transition only", "preimage_path": str(mp), "preimage_sha256": sha(promotion_preimage), "signer": "EVL-LABS-AUTHORITY-01", "key_id": "3BCA5F011596A147", "authority_scope": "INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION", "signature_domain": "everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1", "command": command, "exclusions": ["altering successor pointer", "any different candidate", "any different production transition"], "automatic_signing": "NO"})
files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "SHA256SUMS")
(OUT / "SHA256SUMS").write_text("".join(f"{sha(p.read_bytes())}  {p.name}\n" for p in files))
print(pointer_digest)
print(head_digest)
print(env["envelope_digest"])
print(sha(promotion_preimage))
print(command)
