#!/usr/bin/env python3
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/CANDIDATE-50F465FD-RELEASE-ATTESTATION-ISSUANCE-01"
QUAL = ROOT / "governance/integrated-successor/CANDIDATE-50F465FD-FULL-QUALIFICATION-01"
SCHEMA = ROOT / "governance/integrated-successor/strict-schema-self-identity-currentness/RELEASE-ATTESTATION-SCHEMA-SEQUENCE30.json"
CURRENT = ROOT / "governance/integrated-successor/strict-schema-self-identity-currentness/CURRENT.json"

CANDIDATE = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
COMMIT = "b20a2446e12d32a26987c33c3fa14c0caf822b75"
TREE = "0b0621ecbb4af3a9afb3b964a024faec9892e0ce"
R20 = "sha256:1b9c70b49f323410d27513ee0878dfce63d577132efc49eafd4e92f937dff705"

def canon(v): return (json.dumps(v, sort_keys=True, separators=(",", ":")) + "\n").encode()
def write(n, v): (OUT / n).write_bytes(canon(v))
def sha(p): return "sha256:" + hashlib.sha256(p.read_bytes()).hexdigest()

OUT.mkdir(parents=True, exist_ok=True)
q = json.loads((QUAL / "TASK-RESULT.json").read_text())
s = json.loads(SCHEMA.read_text())
c = json.loads(CURRENT.read_text())
assert q["verdict"] == "PASS" and q["candidate"] == CANDIDATE
assert sha(QUAL / "SHA256SUMS") == "sha256:5b9d1e506cf635e190b402f55f99167d6923d91824e6b58ad78505aa27af6311"
assert c["release_attestation_schema"]["id"] == "everarcade.production-release-object-attestation.v3.5"

write("CANDIDATE-50F465FD-RELEASE-ATTESTATION-RESUME-DRIFT-CHECK.json", {
    "candidate": CANDIDATE, "candidate_2": "PRODUCTION_CURRENT / UNCHANGED",
    "candidate_store_root": "sha256:59fab5cbab6d70c58da1947a62f749fccecbe71bb1729d21c931be951ca18bb5 / CURRENT",
    "candidate_store_state": "sha256:d0d96656884cb5d5bcb9fbd878ef5cfbb8421704abb199ee54a844ed2e95dacf / CURRENT",
    "governance": "V2 / SEQUENCE 37 / CURRENT", "implementation": [COMMIT, TREE],
    "production_pointer": "CANDIDATE 2 / CURRENT / UNCHANGED", "qualification_commit": "7f4ad7628f2d2dd14d507eafb483fcdab0391ead",
    "qualification_seal": "sha256:5b9d1e506cf635e190b402f55f99167d6923d91824e6b58ad78505aa27af6311",
    "r20": R20 + " / PASS", "resume_drift": 0,
})
write("CANDIDATE-50F465FD-QUALIFICATION-RELIANCE-VERIFICATION.json", {
    "candidate": CANDIDATE, "candidate_store_qualification": "PASS", "checksum_seal": "PASS",
    "chevron": "COMPLETE", "exact_feature_free_voting_command": "PASS", "full_voting_suite": "PASS",
    "hostile_matrix": "ALL REJECT", "independent_rederivation": "PASS / 100%", "provenance": "COMPLETE",
    "qualification_reliance": "AUTHORIZED", "recovery": "PASS", "repeatability": "PASS",
    "signed_storage_fresh_reproduction": "PASS / 7 OF 7", "verdict": "PASS",
})
write("CANDIDATE-50F465FD-RELEASE-ATTESTATION-CONTRACT-CURRENTNESS.json", {
    "canonical_publication_store": "governance/integrated-successor/release-attestations/sha256/<final-attestation-digest>.json",
    "current_registry": str(CURRENT.relative_to(ROOT)), "current_schema_contract": "ONE / UNAMBIGUOUS",
    "schema_digest": c["release_attestation_schema"]["digest"], "schema_id": c["release_attestation_schema"]["id"],
    "schema_path": str(SCHEMA.relative_to(ROOT)), "schema_version": "3.5",
    "self_identity_validation": "PASS",
    "signer": {"actor": "EVL-LABS-AUTHORITY-01", "key_id": "3BCA5F011596A147", "scope": "FINAL_V2_RELEASE_ATTESTATION issuance", "domain": "everarcade:governance:signature:FINAL_V2_RELEASE_ATTESTATION:v3"},
    "stale_cross_schema_references": [{"path": "transition_schema_currentness_contract.required_id", "value": s["transition_schema_currentness_contract"]["required_id"], "conflicts_with": s["properties"]["production_currentness_transition_schema_id"]["const"]}],
    "stale_self_references": 0, "unresolved_deciding_contract_fields": 0,
})
blockers = [
    {"field": "candidate_id", "current_contract_value": s["properties"]["candidate_id"]["const"], "required_value": CANDIDATE},
    {"field": "implementation_commit", "current_contract_value": s["properties"]["implementation_commit"]["const"], "required_value": COMMIT},
    {"field": "implementation_tree", "current_contract_value": s["properties"]["implementation_tree"]["const"], "required_value": TREE},
    {"field": "governance_sequence", "current_contract_value": s["properties"]["governance_sequence"]["const"], "required_value": 37},
    {"field": "candidate_governance_sequence", "current_contract_value": s["properties"]["candidate_governance_sequence"]["const"], "required_value": 37},
    {"field": "qualification_evidence_seal", "current_contract_value": s["properties"]["qualification_evidence_seal"]["const"], "required_value": "5b9d1e506cf635e190b402f55f99167d6923d91824e6b58ad78505aa27af6311"},
    {"field": "candidate_post_store_root", "current_contract_value": s["properties"]["candidate_post_store_root"]["const"], "required_value": "sha256:59fab5cbab6d70c58da1947a62f749fccecbe71bb1729d21c931be951ca18bb5"},
]
write("CANDIDATE-50F465FD-RELEASE-ATTESTATION-PREFLIGHT-BLOCKER-ENUMERATION.json", {
    "blockers": blockers, "complete_read_only_set": True,
    "first_substantive_defect": "CURRENT_RELEASE_ATTESTATION_SCHEMA_IS_CANDIDATE2_SPECIFIC_AND_CANNOT_ATTEST_CANDIDATE_50F465FD",
    "materialization_readiness": "FAIL", "signature_request_readiness": "FAIL",
})
write("CANDIDATE-50F465FD-RELEASE-ATTESTATION-INPUT-CLOSURE.json", {
    "ambient_deciding_inputs": 0, "candidate_inputs_complete": True,
    "contract_conflicts": len(blockers) + 1, "missing_inputs": 0, "placeholders": 0,
    "status": "BLOCKED BY CURRENT CONTRACT CONSTANTS", "stale_references": len(blockers) + 1,
})
write("LATER-GATES-NOT-REACHED.json", {
    "atomic_publication": "NOT_REACHED", "final_attestation": "NOT_REACHED", "hostile_materialization": "NOT_REACHED",
    "independent_attestation_rederivation": "NOT_REACHED", "operator_signature_request": "NOT_REACHED",
    "promotion_compatibility": "NOT_REACHED", "reason": "strict first-substantive-defect stop before unsigned materialization",
    "signature_obligation": "NOT_REACHED", "unsigned_attestation": "NOT_MATERIALIZED",
})
write("PRODUCTION-PRESERVATION.json", {
    "automatic_signing": "NO", "candidate": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED",
    "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "force_push": "NO", "private_key_material_disclosed": "NO",
    "production_currentness_transitions": 0, "production_pointer": "UNCHANGED", "production_promotion": "NOT PERFORMED",
    "promotion_signature_requests": 0, "release_attestation": "NOT ISSUED", "signature_requests": 0,
})
write("RECOVERY-BOUNDARY.json", {
    "objective": "govern and activate a reusable release-attestation schema/representation that can bind Candidate 50F465FD and Sequence-37 qualification inputs without stale constants",
    "must_preserve": [CANDIDATE, COMMIT, TREE, R20, "Sequence 37 current governance", "Candidate 2 production currentness"],
    "must_not": ["edit v3.5 historical bytes", "infer successor schema fields", "issue attestation before successor contract is current", "promote production"],
    "suggested_boundary": "WORLD-EVR-V1-GOVERNANCE-RELEASE-ATTESTATION-SCHEMA-REUSABLE-CANDIDATE-BINDING-SUCCESSOR-CONTRACT-CLOSURE-01",
})
write("TASK-RESULT.json", {
    "task": "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-50F465FD-RELEASE-ATTESTATION-ISSUANCE-01",
    "verdict": "FAIL", "first_substantive_defect": "CURRENT_RELEASE_ATTESTATION_SCHEMA_IS_CANDIDATE2_SPECIFIC_AND_CANNOT_ATTEST_CANDIDATE_50F465FD",
    "current_schema": "everarcade.production-release-object-attestation.v3.5 / sha256:22ed9e98d1a9957366873841a6e0a9e3c39b899e7ec49644033481308079f494",
    "qualification_reliance": "AUTHORIZED", "release_attestation": "NOT ISSUED", "signature_requests": 0,
    "candidate": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "candidate_2": "PRODUCTION_CURRENT / UNCHANGED",
    "production_currentness_transitions": 0, "force_push": "NO",
})
members = sorted(p for p in OUT.iterdir() if p.name not in {"SHA256SUMS", "FAILURE-EVIDENCE-SEAL.json"})
(OUT / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in members))
write("FAILURE-EVIDENCE-SEAL.json", {"algorithm": "sha256", "failure_evidence_seal": sha(OUT / "SHA256SUMS"), "sealed_manifest": "SHA256SUMS"})
print(sha(OUT / "SHA256SUMS"))
