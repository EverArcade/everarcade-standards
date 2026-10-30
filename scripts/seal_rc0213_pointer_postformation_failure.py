#!/usr/bin/env python3
"""Seal the first post-formation downstream schema-currentness defect."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01"
TASK = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01 — FINAL RESUME AFTER PRODUCTION-CURRENT POINTER CONTRACT COMPLETENESS CLOSURE"
DEFECT = "RELEASE_ATTESTATION_SCHEMA_V3_4_SELF_ID_LITERAL_STALE_V3_3"


def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


base = {"task": TASK, "governance": "V2 / SEQUENCE 29", "subject": "sha256:82fdd0d23ca3788f04fb6d5c19c9a2e86b0323cfdccd759ad82f91589b3330e8"}
write("CANDIDATE2-RELEASE-ATTESTATION-READINESS-AFTER-PRODUCTION-POINTER-FORMATION.json", {**base, "result": "FAIL", "first_defect": DEFECT, "pointer_formation": "COMPLETED BEFORE DEFECT / CANONICAL / CURRENT", "actual_pointer_digest": "sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2", "production_predecessor_current_head_digest": "sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a", "release_attestation_schema_declared_id": "everarcade.production-release-object-attestation.v3.4", "stale_internal_const": {"field": "release_attestation_schema_id", "value": "everarcade.production-release-object-attestation.v3.3"}, "schema_validation": "FAIL", "stale_deciding_references": 1, "release_attestation_issuance_readiness": "FAIL", "release_attestation": "NOT ISSUED", "required_recovery_boundary": "STRICT CROSS-SCHEMA SELF-IDENTITY/CURRENTNESS CLOSURE FOR SEQUENCE-29 RELEASE-ATTESTATION AND PROMOTION SCHEMAS"})
write("SEQUENCE29-PRODUCTION-CURRENT-POINTER-SYSTEMIC-SWEEP.json", {**base, "result": "FAIL", "first_defect": DEFECT, "pointer_domain_readers_writers": "PASS", "pointer_recovery_publication": "PASS", "release_attestation_consumers": "FAIL / V3.4 SELF-ID CONST STALE V3.3", "promotion_consumers": "NOT_REACHED / NON_VOTING AFTER DEFECT", "unresolved_pointer_references": 0, "ambiguous_pointer_sources": 0, "bypass_capable_legacy_pointer_readers": 0, "ungoverned_textual_fallbacks": 0, "stale_deciding_schema_references": 1, "canonical_mutation_after_defect": 0})
write("POST-POINTER-FORMATION-FIRST-DEFECT.json", {**base, "first_defect": DEFECT, "detected_at_gate": "CANDIDATE 2 ATTESTATION READINESS / STRICT V3.4 VALIDATION", "evidence": "release-attestation v3.4 schema properties.release_attestation_schema_id.const equals v3.3", "pointer_status": "FORMED / CANONICAL / CURRENT", "pointer_atomicity": "PASS / PARTIAL FORMATION 0", "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "release_attestation": "NOT ISSUED", "production_current": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "production_transitions": 0, "later_gates": "NOT_REACHED / NON_VOTING", "required_recovery_boundary": "STRICT CROSS-SCHEMA SELF-IDENTITY/CURRENTNESS CLOSURE FOR SEQUENCE-29 RELEASE-ATTESTATION AND PROMOTION SCHEMAS", "result": "FAIL"})
write("TASK-RESULT.json", {**base, "result": "FAIL", "first_defect": DEFECT, "completed_before_defect": {"pointer": "FORMED / CANONICAL / CURRENT", "pointer_digest": "sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2", "production_predecessor_current_head_digest": "sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a", "signature": "VALID", "cas_derivation": "PASS / 100%", "unique_head": "PASS / COMPETING HEADS 0", "restart_idempotency": "PASS", "hostile_pointer_matrix": "ALL REJECT"}, "failed_gate": "CANDIDATE 2 RELEASE-ATTESTATION ISSUANCE READINESS", "later_gates": "NOT_REACHED / NON_VOTING", "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "release_attestation": "NOT ISSUED", "production_current": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "production_transitions": 0, "force_push": "NO"})
(OUT / "REVIEW-SUMMARY.md").write_text("# RC-02.13 production-current pointer formation\n\nFAIL at the first post-formation downstream readiness defect. The RC-02.13 pointer was already atomically formed, signed, published, and independently verified before the defect was reached. Its pointer digest is `sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2`; the derived current-head/CAS digest is `sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a`.\n\nThe activated release-attestation schema declares v3.4 but its strict `release_attestation_schema_id` property still has the stale v3.3 constant. Candidate 2 attestation readiness therefore fails closed. No attestation or production transition occurred. Recovery requires a Sequence-29 strict cross-schema self-identity/currentness closure; this formation task does not patch it.\n")
files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "SHA256SUMS")
(OUT / "SHA256SUMS").write_text("".join(f"{sha(p)}  {p.name}\n" for p in files))
print(sha(OUT / "SHA256SUMS"))
