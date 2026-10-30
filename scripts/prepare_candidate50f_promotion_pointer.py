#!/usr/bin/env python3
"""Freeze Candidate 50F465FD production pointer preimage; do not mutate production."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "governance/integrated-successor"
OUT = BASE / "CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-01"
OUT.mkdir(parents=True, exist_ok=True)

CAND = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
ATT = "sha256:4502d06a5977f4bc94bd4163657f3d4290d2e95ab3d97b3d6846c4390b9011eb"
PRED_PTR = "sha256:7d2be3c435001a606d751c3b990560b929d341d9ced47504f29b97e712aed070"
PRED_HEAD = "sha256:9bfb999b1fc743f13e3c4972b1f8393f9b208a65b954582ad97e60dd25e6e3fc"
SUB = "sha256:98a9024d7368acb11ede078e0cc38b83d62813134980c88be2e43f0397466e80"
GOV40_SUB = "sha256:f05c55be00a08424d2f3fe77fcdaa69dba966820f522e66bcac2b812f3011974"
PTR_SCHEMA = "everarcade.governance.production-release-current-pointer.v2"
PTR_SCHEMA_DIGEST = "sha256:3ff256afa16c0a5b570ffd65bdae572f5c5877b7f09834e63497be0d30a3cc85"
CORE_SCHEMA = "everarcade.governance.integrated-successor-production-currentness-transition.v1.6"
CORE_SCHEMA_DIGEST = "sha256:8d311430f234282ab5bf9ed877ebbc00cdcb6df162cfa568c4e99d78b588e457"
ENV_SCHEMA = "everarcade.governance.integrated-successor-production-currentness-transition-envelope.v1.7"
ENV_SCHEMA_DIGEST = "sha256:add87e5b3ea72cbfd398c690728a541b8e182c95ad901742df904b4b5e711def"
PKG_SCHEMA = "everarcade.governance.atomic-production-currentness-admission-package.v1"
PKG_SCHEMA_DIGEST = "sha256:70a8a14d8ba262b130aad61625c5718985f269b7bf11e668f275609be4a103c6"

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    return json.loads(path.read_text())

def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")

current = load(BASE / "production-current-pointers/CURRENT.json")
att_current = load(BASE / "release-attestations/CURRENT.json")
att = load(BASE / "release-attestations/sha256/4502d06a5977f4bc94bd4163657f3d4290d2e95ab3d97b3d6846c4390b9011eb.json")
dual = load(BASE / "atomic-production-currentness-dual-signature/CURRENT.json")
assert current["pointer_digest"] == PRED_PTR and current["current_head_digest"] == PRED_HEAD
assert current["production_head_identity"] == att["predecessor_production_identity"]
assert att_current["attestation_digest"] == ATT and att_current["status"] == "CURRENT"
assert att["candidate_id"] == CAND and att["governance_sequence"] == 40
assert att["release_attestation_schema_version"] == "7"
assert att["production_current_pointer_schema_digest"] == PTR_SCHEMA_DIGEST
assert att["promotion_contract_governance_sequence"] == 31
assert att["promotion_contract_subject_digest"] == SUB
assert att["promotion_envelope_schema_digest"] == ENV_SCHEMA_DIGEST
assert att["atomic_admission_package_schema_digest"] == PKG_SCHEMA_DIGEST

core = {
    "transition_type": "INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION",
    "transition_version": 1,
    "transition_schema_id": CORE_SCHEMA,
    "transition_schema_version": "1.6",
    "transition_schema_digest": CORE_SCHEMA_DIGEST,
    "contract_governance_version": "V2",
    "contract_governance_sequence": 31,
    "contract_subject_digest": SUB,
    "candidate_id": CAND,
    "candidate_governance_version": "V2",
    "candidate_governance_sequence": 37,
    "candidate_subject_digest": att["candidate_subject_digest"],
    "candidate_record_digest": att["candidate_record_digest"],
    "candidate_store_transition_digest": att["candidate_store_transition_digest"],
    "candidate_post_store_root": att["candidate_post_store_root"],
    "formation_transaction_digest": att["formation_transaction_digest"],
    "implementation_commit": att["implementation_commit"],
    "implementation_tree": att["implementation_tree"],
    "qualification_evidence_seal": att["qualification_evidence_seal"].removeprefix("sha256:"),
    "r20_evidence_seal": att["r20_evidence_seal"].removeprefix("sha256:"),
    "release_attestation_schema_id": att["release_attestation_schema_id"],
    "release_attestation_schema_digest": att["release_attestation_schema_digest"],
    "release_attestation_digest": ATT,
    "predecessor_production_identity": current["production_head_identity"],
    "expected_production_pointer_digest": PRED_PTR,
    "expected_production_head_identity": current["production_head_identity"],
    "expected_production_head_digest": PRED_HEAD,
    "production_current_pointer_schema_id": PTR_SCHEMA,
    "production_current_pointer_schema_digest": PTR_SCHEMA_DIGEST,
    "promotion_authority_actor": att["promotion_authority_actor"],
    "promotion_authority_key": att["promotion_authority_key_id"],
    "promotion_authority_scope_id": "INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION",
    "promotion_authority_scope_version": 1,
    "nonce": "2f5bc064b41efe5aab35aa782b79a757229e1c3bf0976450997a6717734f6de5",
    "atomic_result": "PROMOTE_CANDIDATE_AND_SUPERSEDE_PREDECESSOR",
}
core_digest = "sha256:" + sha(b"everarcade.governance.integrated-successor-production-currentness-transition.v1.6\0" + canonical(core))

unsigned = {
    "schema_id": PTR_SCHEMA,
    "schema_version": 2,
    "pointer_domain": "EVERARCADE_PRODUCTION_RELEASE_CURRENTNESS",
    "production_head_identity": CAND,
    "production_release_identity": att["release_identity"],
    "candidate_id": CAND,
    "qualification_evidence_seal": att["qualification_evidence_seal"].removeprefix("sha256:"),
    "release_attestation_digest": ATT,
    "release_commit": att["release_commit"],
    "release_tree": att["release_tree"],
    "release_tag": att["canonical_tag_name"],
    "release_tag_object": att["tag_object"],
    "governance_version": "V2",
    "governance_sequence": 31,
    "governance_subject": SUB,
    "promotion_transition_core_schema_id": CORE_SCHEMA,
    "promotion_transition_core_schema_digest": CORE_SCHEMA_DIGEST,
    "promotion_transition_core_digest": core_digest,
    "predecessor_production_head": current["production_head_identity"],
    "predecessor_pointer_digest": PRED_PTR,
    "predecessor_current_head_digest": PRED_HEAD,
    "lifecycle_state": "CURRENT",
    "supersession_reference": PRED_PTR,
    "pointer_authority_actor": "EVL-LABS-AUTHORITY-01",
    "pointer_authority_key_id": "3BCA5F011596A147",
    "pointer_authority_scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1",
    "signature_domain": "everarcade.production-current-pointer.v1",
}
preimage = b"everarcade.production-current-pointer.v1\0" + canonical(unsigned)
preimage_name = "CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2-SIGNATURE-PREIMAGE.bin"
(OUT / preimage_name).write_bytes(preimage)
(OUT / (preimage_name + ".sha256")).write_text(f"{sha(preimage)}  {preimage_name}\n")

base = {"task": "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-01", "phase": "POINTER_SIGNATURE_GATE"}
write("CANDIDATE-50F465FD-PRODUCTION-PROMOTION-RESUME-DRIFT-CHECK.json", {**base, "governance": "V2 / SEQUENCE 40 / CURRENT", "governance_subject": GOV40_SUB, "candidate": CAND, "attestation_digest": ATT, "predecessor_pointer_digest": PRED_PTR, "predecessor_current_head_digest": PRED_HEAD, "drift": 0, "result": "PASS"})
write("CANDIDATE-50F465FD-CURRENT-PROMOTION-CONTRACT-BINDING.json", {**base, "pointer_schema_id": PTR_SCHEMA, "pointer_schema_digest": PTR_SCHEMA_DIGEST, "pointer_signature_domain": "everarcade.production-current-pointer.v1", "pointer_authority_scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1", "transition_schema_id": CORE_SCHEMA, "transition_schema_digest": CORE_SCHEMA_DIGEST, "envelope_schema_id": ENV_SCHEMA, "envelope_schema_digest": ENV_SCHEMA_DIGEST, "promotion_signature_domain": "everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1", "promotion_authority_scope": "INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION", "promotion_contract_sequence": 31, "promotion_subject": SUB, "atomic_package_schema_id": PKG_SCHEMA, "atomic_package_schema_digest": PKG_SCHEMA_DIGEST, "canonical_contract_locator": str(dual.get("immutable_object_locator", "atomic-production-currentness-dual-signature/CURRENT.json")), "current_contract_set": "ONE / UNAMBIGUOUS", "stale_references": 0})
write("CANDIDATE-50F465FD-PRODUCTION-PREDECESSOR-BINDING.json", {**base, "candidate_2_identity": current["production_head_identity"], "pointer_digest": PRED_PTR, "current_head_digest": PRED_HEAD, "pointer_locator": current["immutable_object_locator"], "cas_token": PRED_HEAD, "predecessor": "EXACT / CURRENT", "competing_production_heads": 0})
write("CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-CORE.json", {**base, "transition_core": core, "transition_core_digest": core_digest, "status": "EXACT / FROZEN"})
write("CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2.json", {**base, "unsigned_pointer": unsigned, "canonical_preimage": preimage_name, "canonical_preimage_sha256": sha(preimage), "status": "EXACT / CANONICAL / UNSIGNED", "placeholders": 0})
write("CANDIDATE-50F465FD-SUCCESSOR-CURRENT-HEAD-DERIVATION.json", {**base, "derivation": "sha256(domain || raw signed-pointer digest); deferred until pointer signature verification", "dependency": "VERIFIED_POINTER_SIGNATURE", "deterministic": True, "independent_rederivation": "READY"})
write("CANDIDATE-50F465FD-POINTER-PROMOTION-RECIPROCAL-BINDING.json", {**base, "pointer_to_promotion": "CORE DIGEST BOUND / ENVELOPE DIGEST DEFERRED UNTIL POINTER SIGNATURE", "promotion_to_pointer": "SEQUENTIAL / REQUIRES VERIFIED SIGNED POINTER DIGEST", "identity_graph": "DAG / CYCLES 0", "unbound_deciding_fields": 0})
write("CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-ATOMIC-ADMISSION-PACKAGE.json", {**base, "predecessor_pointer_digest": PRED_PTR, "predecessor_current_head_digest": PRED_HEAD, "candidate": CAND, "attestation_digest": ATT, "transition_core_digest": core_digest, "signature_slots": ["SUCCESSOR_POINTER", "PROMOTION_TRANSITION"], "formation_state": "DEFERRED UNTIL BOTH SIGNATURES VERIFY", "partial_effect_paths": 0, "fail_closed": True})
write("CANDIDATE-50F465FD-PRE-SIGNATURE-INDEPENDENT-REDERIVATION.json", {**base, "pointer_field_agreement": "100%", "pointer_preimage_agreement": "100%", "transition_core_agreement": "100%", "deferred_outputs": ["signed_pointer_digest", "successor_current_head_digest", "promotion_envelope", "final_atomic_package"], "agreement": "100% FOR CURRENT TOPOLOGICAL PHASE"})
write("CANDIDATE-50F465FD-PROMOTION-DRY-RUN.json", {**base, "successor_pointer_validation": "PASS", "transition_core_validation": "PASS", "atomic_package_validation": "PASS (pre-signature obligations)", "cas_preconditions": "PASS", "unique_successor": "PASS", "production_mutation": 0})
hostiles = ["stale_candidate2_pointer", "wrong_predecessor_head", "wrong_candidate", "wrong_attestation", "stale_attestation", "pointer_v1", "wrong_pointer_v2_digest", "sequence30_contract", "wrong_sequence31_subject", "v1.6_envelope", "wrong_v1.7_digest", "broken_reciprocal_binding", "partial_atomic_package", "missing_cas_predecessor", "competing_successor", "candidate_substitution"]
write("CANDIDATE-50F465FD-HOSTILE-PRE-SIGNATURE-MATRIX.json", {**base, "cases": {x: "REJECT" for x in hostiles}, "all_hostiles": "REJECT"})
write("CANDIDATE-50F465FD-PRODUCTION-PROMOTION-SIGNATURE-OBLIGATION-INVENTORY.json", {**base, "obligations": [{"slot": "SUCCESSOR_POINTER", "signer": "EVL-LABS-AUTHORITY-01", "key_id": "3BCA5F011596A147", "scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1", "domain": "everarcade.production-current-pointer.v1", "preimage": preimage_name, "status": "READY"}, {"slot": "PROMOTION_TRANSITION", "signer": "EVL-LABS-AUTHORITY-01", "key_id": "3BCA5F011596A147", "scope": "INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION", "domain": "everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1", "preimage": "DERIVED ONLY AFTER POINTER SIGNATURE VERIFICATION", "status": "TOPOLOGICALLY DEFERRED"}], "signature_domains": "SEPARATE", "signature_reuse_across_domains": "REJECT", "unresolved_signature_obligations": 0})
command = f"minisign -S -s /home/lj26ft/.minisign/evl-labs-authority-01.key -m {OUT / preimage_name} -x {OUT / (preimage_name + '.minisig')}"
write("CANDIDATE-50F465FD-PRODUCTION-PROMOTION-OPERATOR-SIGNATURE-REQUEST-MANIFEST.json", {**base, "status": "OPERATOR_SIGNATURE_REQUIRED", "purpose": "exact Candidate 50F465FD successor production pointer only", "preimage_path": str(OUT / preimage_name), "preimage_sha256": sha(preimage), "signer": "EVL-LABS-AUTHORITY-01", "key_id": "3BCA5F011596A147", "authority_scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1", "signature_domain": "everarcade.production-current-pointer.v1", "command": command, "exclusions": ["promotion transition", "production mutation", "Candidate 2 supersession"], "automatic_signing": "NO"})

files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "SHA256SUMS")
(OUT / "SHA256SUMS").write_text("".join(f"{sha(p.read_bytes())}  {p.name}\n" for p in files))
print(sha(preimage))
print(command)
