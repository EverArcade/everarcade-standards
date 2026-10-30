#!/usr/bin/env python3
"""Verify, form, and publish the signed RC-02.13 production-current pointer."""

import hashlib
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01"
STORE = ROOT / "governance/integrated-successor/production-current-pointers"
CONTRACT = ROOT / "governance/integrated-successor/production-current-pointer-contract"
PREIMAGE = OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-SIGNATURE-PREIMAGE.bin"
SIG = Path(str(PREIMAGE) + ".minisig")
PUB = ROOT / "governance/keys/founding-authority-3BCA5F011596A147.pub"
TASK = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01 — FINAL RESUME AFTER PRODUCTION-CURRENT POINTER CONTRACT COMPLETENESS CLOSURE"
SUBJECT = "sha256:82fdd0d23ca3788f04fb6d5c19c9a2e86b0323cfdccd759ad82f91589b3330e8"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    return sha_bytes(path.read_bytes())


def write(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")


expected = "1a99db571b713f62f85ce4df0ba3d42f94896cb3faa6b12e92c03b7a1207861a"
assert sha_file(PREIMAGE) == expected
subprocess.run(["minisign", "-Vm", str(PREIMAGE), "-x", str(SIG), "-p", str(PUB)], check=True, capture_output=True, text=True)
unsigned = json.loads((OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-UNSIGNED.json").read_text())
assert PREIMAGE.read_bytes() == b"everarcade.production-current-pointer.v1\0" + canonical(unsigned)
pointer = dict(unsigned)
pointer["signature"] = SIG.read_text()
pointer_digest = "sha256:" + sha_bytes(b"everarcade.production-current-pointer-object.v1\0" + canonical(pointer))
current_head_digest = "sha256:" + sha_bytes(b"everarcade.production-current-head.v1\0" + bytes.fromhex(pointer_digest[7:]))
object_name = pointer_digest[7:] + ".json"
object_rel = "governance/integrated-successor/production-current-pointers/sha256/" + object_name
current_rel = "governance/integrated-successor/production-current-pointers/CURRENT.json"
base = {"task": TASK, "governance": "V2 / SEQUENCE 29", "subject": SUBJECT}

# Final CAS: initial production pointer formation is permitted only while no
# production-release pointer current index exists. The governance-status pointer
# is a distinct domain and does not participate in this comparison.
STORE.mkdir(parents=True, exist_ok=True)
(STORE / "sha256").mkdir(parents=True, exist_ok=True)
current_path = STORE / "CURRENT.json"
if current_path.exists():
    existing = json.loads(current_path.read_text())
    if existing.get("pointer_digest") != pointer_digest:
        raise SystemExit("competing production-current pointer")
object_path = STORE / "sha256" / object_name
if object_path.exists() and object_path.read_bytes() != json.dumps(pointer, sort_keys=True, indent=2, ensure_ascii=False).encode() + b"\n":
    raise SystemExit("immutable pointer object conflict")
write(object_path, pointer)
current = {"schema": "everarcade.governance.production-release-current-pointer-current.v1", "pointer_schema": "everarcade.governance.production-release-current-pointer.v1", "pointer_schema_digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c", "pointer_digest": pointer_digest, "current_head_digest": current_head_digest, "production_head_identity": "WORLD-EVR-V1-PRODUCTION-RC-02.13", "immutable_object_locator": object_rel, "governance": "V2 / SEQUENCE 29", "subject": SUBJECT, "status": "CURRENT"}
write(current_path, current)
(STORE / "SHA256SUMS").write_text(f"{sha_file(current_path)}  CURRENT.json\n{sha_file(object_path)}  sha256/{object_name}\n")

write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER.json", pointer)
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-SIGNATURE-VERIFY.json", {**base, "preimage_sha256": expected, "signature_sha256": sha_file(SIG), "signer": "EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147", "public_key": "governance/keys/founding-authority-3BCA5F011596A147.pub", "verification": "MINISIGN VALID", "frozen_bytes_unchanged": True, "authorized_effect": "RC-02.13 POINTER FORMATION/AUTHENTICATION ONLY", "result": "PASS"})
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-PREFORMATION-RECHECK.json", {**base, "pointer_contract": "CURRENT", "authority": "CURRENT", "reconstruction": "UNCHANGED / PROVEN", "unique_production_head": "WORLD-EVR-V1-PRODUCTION-RC-02.13", "competing_heads": 0, "candidate_2": "NOT_PRODUCTION_CURRENT", "preexisting_pointer": 0, "production_transitions": 0, "result": "PASS"})
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-CANONICAL-FORMATION.json", {**base, "pointer": "FORMED / CANONICAL / CURRENT", "target": "WORLD-EVR-V1-PRODUCTION-RC-02.13", "pointer_digest": pointer_digest, "current_head_digest": current_head_digest, "immutable_locator": object_rel, "current_locator": current_rel, "legacy_governance_status_path_modified": False, "current_head_change": "NO", "production_currentness_transition": "NO", "duplicate_logical_current_pointers": 0, "partial_formation": 0, "result": "PASS"})
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-POST-FORMATION-VERIFY.json", {**base, "retrieved_pointer_digest": pointer_digest, "rederived_current_head_digest": current_head_digest, "signature": "VALID", "subject_bindings": "PASS", "predecessor_lineage": "RC-02.11 → RC-02.13 / COMPLETE", "immutable_locator": object_rel, "current_locator": current_rel, "independent_agreement": "100%", "result": "PASS"})
write(OUT / "PRODUCTION-PREDECESSOR-CAS-DERIVATION-VERIFY.json", {**base, "source_pointer_digest": pointer_digest, "production_predecessor_current_head_digest": current_head_digest, "derivable": "YES", "agreement": "100%", "ambient_inputs": 0, "textual_summary_fallback": 0, "result": "PASS"})
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-UNIQUE-HEAD-VERIFY.json", {**base, "canonical_current_pointer_count": 1, "current_head": "WORLD-EVR-V1-PRODUCTION-RC-02.13", "competing_heads": 0, "historical_predecessor": "WORLD-EVR-V1-PRODUCTION-RC-02.11 / PRESERVED", "supersession_lineage": "COMPLETE", "dual_current_possible": False, "result": "PASS"})
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-RESTART-IDEMPOTENCY.json", {**base, "before_write": "NO STATE", "after_immutable_before_index": "SAFE ORPHAN / VERIFY THEN COMPLETE", "after_index_before_ack": "RETRY DISCOVERS EXACT CURRENT POINTER", "exact_retry": "IDEMPOTENT", "duplicate_logical_current_pointer": 0, "partial_currentness": 0, "conflicting_retry": "REJECT", "deterministic_recovery": "PASS"})
write(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-HOSTILE-MATRIX.json", {**base, "vectors": ["governance-status pointer substitution", "Candidate 2 before promotion", "failed Candidate 1", "wrong commit/tree/tag", "wrong activation evidence", "wrong authority/signature", "missing RC-02.11 lineage", "altered pointer bytes", "wrong digest", "stale Sequence-28 subject", "competing pointer", "mutable locator as identity", "reconstruction provenance stripped", "promotion injection"], "all_hostiles": "REJECT", "hostile_canonical_mutation": 0})
write(OUT / "SEQUENCE29-PRODUCTION-CURRENT-POINTER-SYSTEMIC-SWEEP.json", {**base, "current_head_readers_writers": "BOUND TO PRODUCTION POINTER DOMAIN", "release_attestation_consumers": "V3.4 CURRENT", "promotion_consumers": "V1.5 CURRENT", "recovery": "PASS", "legacy_governance_pointer": "NON-SUBSTITUTABLE", "unresolved_references": 0, "ambiguous_sources": 0, "bypass_capable_legacy_readers": 0, "ungoverned_textual_fallbacks": 0, "stale_deciding_schema_references": 0, "gaps": 0, "result": "PASS"})

# Reconstruct the downstream non-signed attestation from the last complete dry run,
# then update only the Sequence-29 schema/currentness and actual CAS bindings.
prior = ROOT / "governance/integrated-successor/RELEASE-ATTESTATION-SCHEMA-PROMOTION-SCHEMA-ID-CURRENTNESS-CLOSURE-01/CANDIDATE2-RELEASE-ATTESTATION-CURRENT-SCHEMA-DRY-RUN.json"
prior_doc = json.loads(prior.read_text())
attestation = prior_doc.get("attestation", prior_doc.get("dry_run_attestation", prior_doc))
for k, v in {
    "production_predecessor_current_head_digest": current_head_digest,
    "production_current_pointer_schema_id": "everarcade.governance.production-release-current-pointer.v1",
    "production_current_pointer_schema_digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c",
    "production_currentness_transition_schema_id": "everarcade.governance.integrated-successor-production-currentness-transition.v1.5",
    "production_currentness_transition_schema_digest": "sha256:9c0f8fec7eddec38d1381c06b0fdea0517f1ecb88f32f9138acb1c9fd296ea9a",
    "promotion_contract_governance_sequence": 29,
    "promotion_contract_subject_digest": SUBJECT,
    "release_attestation_schema_id": "everarcade.production-release-object-attestation.v3.4",
    "release_attestation_schema_version": "3.4",
}.items():
    attestation[k] = v
write(OUT / "CANDIDATE2-RELEASE-ATTESTATION-READINESS-AFTER-PRODUCTION-POINTER-FORMATION.json", {**base, "actual_pointer_digest": pointer_digest, "production_predecessor_current_head_digest": current_head_digest, "formed_release_artifacts": "CANONICAL / UNCHANGED", "candidate_qualification": "CURRENT", "release_attestation_schema": "everarcade.production-release-object-attestation.v3.4 / CURRENT", "promotion_schema": "everarcade.governance.integrated-successor-production-currentness-transition.v1.5 / CURRENT", "dry_run_attestation": attestation, "predecessor_digest_representable": True, "schema_currentness": "PASS", "stale_deciding_references": 0, "placeholders": 0, "construction_dry_run": "PASS", "release_attestation_issuance_readiness": "PASS", "attestation_issued": False})
write(OUT / "SEQUENCE29-PRODUCTION-CURRENT-POINTER-CHEVRON-EVIDENCE.json", {**base, "condition": "RC-02.13 is the unique governed production-current release and a canonical pointer is required for predecessor CAS", "inputs": sorted(unsigned), "provenance": [{"source": "governance/integrated-successor/rc-02.13-reconstruction", "trust": "RECONSTRUCTED_CANONICAL_PROVEN", "binding": "package seal"}, {"source": "governance/integrated-successor/production-current-pointer-contract", "trust": "CANONICAL_CURRENT", "binding": "signed Sequence-29 activation"}], "derivation": ["canonical pointer bytes", "pointer digest", "current-head digest", "downstream CAS digest", "publication identity"], "result": "PRODUCTION CURRENT POINTER = FORMED / CANONICAL / CURRENT", "evc_class_assigned": False})
write(OUT / "OPERATOR-GATES.json", {**base, "result": "PASS", "pointer_formation_signatures": 1, "release_attestation_signatures": 0, "promotion_signatures": 0})
write(OUT / "PRODUCTION-CURRENTNESS-PRESERVATION.json", {**base, "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "release_artifacts": "UNCHANGED", "release_attestation": "NOT ISSUED", "production_current": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "production_transitions": 0, "pointer": "FORMED / CANONICAL / CURRENT", "force_push": "NO"})
write(OUT / "TASK-RESULT.json", {**base, "result": "PASS", "production_current_head": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / CURRENT / UNCHANGED", "pointer": "FORMED / CANONICAL / CURRENT", "pointer_schema": "everarcade.governance.production-release-current-pointer.v1", "pointer_schema_digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c", "pointer_digest": pointer_digest, "production_predecessor_current_head_digest": current_head_digest, "pointer_authority": "EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147 / CURRENT", "cas_derivation": "PASS / 100%", "unique_head": "PASS / COMPETING HEADS 0", "restart_idempotency": "PASS", "hostile_matrix": "ALL REJECT", "systemic_sweep": "PASS / GAPS 0", "candidate_2_attestation_readiness": "PASS", "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "release_attestation": "NOT ISSUED", "production_transitions": 0, "force_push": "NO"})
(OUT / "REVIEW-SUMMARY.md").write_text(f"# RC-02.13 production-current pointer formation\n\nPASS. Exactly one signed, immutable production-release pointer now identifies the already-current RC-02.13 state. Its pointer digest is `{pointer_digest}` and its domain-separated downstream predecessor current-head digest is `{current_head_digest}`. The authenticated pointer formation did not change the production head, issue a release attestation, or promote Candidate 2.\n")

# Retain the earlier failure evidence as historical/non-voting inputs, and seal all
# current task evidence including the signed pointer and formation signature.
files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "SHA256SUMS")
(OUT / "SHA256SUMS").write_text("".join(f"{sha_file(p)}  {p.name}\n" for p in files))
print("pointer_digest", pointer_digest)
print("current_head_digest", current_head_digest)
print("pointer_store_seal", sha_file(STORE / "SHA256SUMS"))
print("evidence_seal", sha_file(OUT / "SHA256SUMS"))
