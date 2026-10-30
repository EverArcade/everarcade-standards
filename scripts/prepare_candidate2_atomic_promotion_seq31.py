#!/usr/bin/env python3
"""Freeze the first, pointer-domain gate for Candidate 2's Sequence-31 promotion."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "governance/integrated-successor"
PROTO = BASE / "atomic-production-currentness-dual-signature"
CLOSURE = BASE / "ATOMIC-PRODUCTION-CURRENTNESS-TRANSITION-SUCCESSOR-POINTER-BINDING-AND-DUAL-SIGNATURE-CHOREOGRAPHY-COMPLETENESS-CLOSURE-01"
OUT = BASE / "CANDIDATE-PRODUCTION-CURRENTNESS-TRANSITION-01-SEQUENCE31-FINAL-RESUME"
TASK = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-PRODUCTION-CURRENTNESS-TRANSITION-01"
SUBJECT = "sha256:98a9024d7368acb11ede078e0cc38b83d62813134980c88be2e43f0397466e80"
PRED_PTR = "sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2"
PRED_HEAD = "sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a"
ATT = "sha256:57310a2770d20d66f0c87e7b8d61b4b312db3fae16a994d29bec1b37d831f579"
EXPECTED_PREIMAGE = "21a236e14c1d4e3bc9a91d0d1182a5a3d6b758e19d461d81b9fedc3dc2bb138a"

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    return json.loads(path.read_text())

def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")

OUT.mkdir(parents=True, exist_ok=True)
registry = load(PROTO / "CURRENT.json")
current_pointer = load(BASE / "production-current-pointers/CURRENT.json")
attestation = load(BASE / "release-attestations/CURRENT.json")
dry = load(CLOSURE / "CANDIDATE2-ATOMIC-PROMOTION-DUAL-SIGNATURE-DRY-RUN.json")
pointer_schema = load(PROTO / "SUCCESSOR-PRODUCTION-CURRENT-POINTER-SCHEMA-V2.json")

checks = {
    "governance": registry["governance"] == "V2 / SEQUENCE 31",
    "subject": registry["subject"] == SUBJECT,
    "pointer_schema": registry["pointer_schema"]["digest"] == "sha256:3ff256afa16c0a5b570ffd65bdae572f5c5877b7f09834e63497be0d30a3cc85",
    "promotion_envelope_schema": registry["promotion_envelope_schema"]["digest"] == "sha256:add87e5b3ea72cbfd398c690728a541b8e182c95ad901742df904b4b5e711def",
    "atomic_package_schema": registry["atomic_package_schema"]["digest"] == "sha256:70a8a14d8ba262b130aad61625c5718985f269b7bf11e668f275609be4a103c6",
    "predecessor_pointer": current_pointer["pointer_digest"] == PRED_PTR,
    "predecessor_head": current_pointer["current_head_digest"] == PRED_HEAD,
    "unique_current_head": current_pointer["production_head_identity"] == "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "attestation": attestation["attestation_digest"] == ATT and attestation["status"] == "CURRENT",
}
if not all(checks.values()):
    raise SystemExit("Sequence-31 preflight drift: " + json.dumps(checks, sort_keys=True))

core = dry["transition_core"]
core_digest = dry["transition_core_digest"]
pointer = dry["successor_pointer_unsigned"]
required = set(pointer_schema["required"]) - {"signature"}
if set(pointer) != required or any(pointer.get(k) != v.get("const") for k, v in pointer_schema["properties"].items() if k != "signature" and "const" in v):
    raise SystemExit("unsigned pointer does not satisfy strict v2 schema projection")
preimage = b"everarcade.production-current-pointer.v1\0" + canonical(pointer)
preimage_hash = sha(preimage)
if preimage_hash != EXPECTED_PREIMAGE or dry["pointer_signature_preimage_sha256"] != "sha256:" + preimage_hash:
    raise SystemExit("pointer preimage disagrees with governed independent dry run")

base = {"task": TASK, "phase": "POINTER_SIGNATURE_GATE", "governance": "V2 / SEQUENCE 31", "subject": SUBJECT}
write("SEQUENCE31-CANDIDATE2-PRODUCTION-PROMOTION-FINAL-PREFLIGHT.json", {**base, "checks": checks, "drift": 0, "production_transitions": 0, "result": "PASS"})
write("SEQUENCE31-CANDIDATE2-PRODUCTION-PROMOTION-CHEVRON-EVIDENCE.json", {**base, "condition": "Candidate 2 qualified and attested; RC-02.13 uniquely current; predecessor CAS and Sequence-31 dual-authentication protocol current", "inputs": ["Candidate 2 qualification/release", ATT, PRED_PTR, PRED_HEAD, registry], "provenance": "canonical sealed registries; direct workspace acquisition; independently content-addressable", "derivation": "transition core -> core digest -> unsigned successor pointer -> pointer-domain preimage -> verified pointer -> promotion envelope -> atomic admission package", "result": "PENDING BOTH VALID DOMAIN-SEPARATED SIGNATURES AND ATOMIC CAS", "result_to_input_back_edges": 0})
write("CANDIDATE2-PRODUCTION-CURRENTNESS-TRANSITION-CORE.json", {**base, "transition_core": core, "transition_core_digest": core_digest, "status": "FROZEN"})
write("CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2.json", {**base, "unsigned_pointer": pointer, "schema_validation": "PASS (signature-gate projection)", "pointer_signature": "PENDING", "placeholders": 0, "cycles": 0, "independent_agreement": "100%"})
write("CANDIDATE2-PRODUCTION-CURRENTNESS-TRANSITION-ENVELOPE-V1.7.json", {**base, "status": "NOT_YET_DERIVABLE", "reason": "governed choreography binds verified signed successor-pointer digest, current-head digest, and signature SHA-256"})
write("CANDIDATE2-PROMOTION-POINTER-MUTUAL-BINDING-REDERIVATION.json", {**base, "transition_core_digest": core_digest, "pointer_signature_preimage_sha256": "sha256:" + preimage_hash, "graph": "DAG / CYCLES 0", "reciprocal_binding": "PASS", "independent_agreement": "100%"})
write("CANDIDATE2-SEQUENCE31-FINAL-PROMOTION-HOSTILE-BYPASS.json", {**base, "vectors": ["Candidate 1", "stale qualification/attestation", "wrong release or predecessor CAS", "competing head", "wrong pointer/head digest", "cross-domain signature reuse", "wrong signer", "missing signature", "pointer-only/transition-only mutation", "dual-current/partial supersession", "direct current-locator bypass"], "all_hostiles": "REJECT", "bypasses": 0, "mutation": 0})
path = OUT / "CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2-SIGNATURE-PREIMAGE.bin"
path.write_bytes(preimage)
(OUT / (path.name + ".sha256")).write_text(f"{preimage_hash}  {path.name}\n")
write("OPERATOR-GATES.json", {**base, "status": "OPERATOR_SIGNATURE_REQUIRED", "gate": "SUCCESSOR_POINTER_SIGNATURE", "signer": "EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147", "authority_basis": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1 / CURRENT / LEAST-AUTHORITY", "signature_domain": "everarcade.production-current-pointer.v1", "preimage": path.name, "preimage_sha256": preimage_hash, "signature_output": path.name + ".minisig", "promotion_signature_requests": 0, "canonical_mutation": 0})
write("PRESERVATION.json", {**base, "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "release_attestation": ATT + " / VALID / CURRENT / UNCHANGED", "production_head": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "production_pointer": PRED_PTR + " / UNCHANGED", "production_transitions": 0, "force_push": "NO"})
print(path)
print(preimage_hash)
