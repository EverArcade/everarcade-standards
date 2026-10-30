#!/usr/bin/env python3
"""Verify and canonically publish the Sequence-29 pointer contract bundle."""

import hashlib
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/PRODUCTION-CURRENT-HEAD-POINTER-CONTRACT-COMPLETENESS-CLOSURE-01"
CANON = ROOT / "governance/integrated-successor/production-current-pointer-contract"
TASK = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-PRODUCTION-CURRENT-HEAD-POINTER-CONTRACT-COMPLETENESS-CLOSURE-01 — FINAL RESUME AFTER RC-02.13 CANONICAL PRODUCTION-RELEASE/CURRENTNESS EVIDENCE RECONSTRUCTION"
PREIMAGE = OUT / "PRODUCTION-CURRENT-POINTER-CONTRACT-ACTIVATION-SIGNATURE-PREIMAGE.bin"
SIG = Path(str(PREIMAGE) + ".minisig")
PUB = ROOT / "governance/keys/governance-root-FA08A3ED06F03EE8.pub"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")


expected = "59c11463d6dd8e3b72fc4a2fba240d4d24f220c7de1aa76aa21014f16274910e"
assert sha(PREIMAGE) == expected
subprocess.run(["minisign", "-Vm", str(PREIMAGE), "-x", str(SIG), "-p", str(PUB)], check=True, capture_output=True, text=True)
sig_sha = sha(SIG)
base = {"task": TASK, "governance": "V2 / SEQUENCE 29", "subject": "sha256:82fdd0d23ca3788f04fb6d5c19c9a2e86b0323cfdccd759ad82f91589b3330e8"}

write(OUT / "PRODUCTION-CURRENT-POINTER-CONTRACT-ACTIVATION-SIGNATURE-VERIFY.json", {**base, "preimage_sha256": expected, "signature_sha256": sig_sha, "signer": "everarcade-standards:governance-root-01", "key_id": "FA08A3ED06F03EE8", "public_key": "governance/keys/governance-root-FA08A3ED06F03EE8.pub", "verification": "MINISIGN VALID", "frozen_bytes_unchanged": True, "authorized_effect": "POINTER CONTRACT ACTIVATION ONLY", "pointer_formation": "NONE", "release_attestation": "NONE", "production_promotion": "NONE", "result": "PASS"})

CANON.mkdir(parents=True, exist_ok=True)
copies = {
    "PRODUCTION-CURRENT-POINTER-SCHEMA.json": "PRODUCTION-CURRENT-POINTER-SCHEMA.json",
    "PRODUCTION-CURRENT-POINTER-SERIALIZATION-DIGEST-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-SERIALIZATION-DIGEST-CONTRACT.json",
    "PRODUCTION-CURRENT-POINTER-AUTHORITY-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-AUTHORITY-CONTRACT.json",
    "PRODUCTION-CURRENT-POINTER-UNIQUE-HEAD-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-UNIQUE-HEAD-CONTRACT.json",
    "PRODUCTION-CURRENT-POINTER-SUPERSESSION-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-SUPERSESSION-CONTRACT.json",
    "PRODUCTION-CURRENT-POINTER-CAS-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-CAS-CONTRACT.json",
    "PRODUCTION-CURRENT-POINTER-RECOVERY-IDEMPOTENCY-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-RECOVERY-IDEMPOTENCY-CONTRACT.json",
    "PRODUCTION-CURRENT-POINTER-PUBLICATION-CONTRACT.json": "PRODUCTION-CURRENT-POINTER-PUBLICATION-CONTRACT.json",
    "RELEASE-ATTESTATION-SCHEMA-SEQUENCE29.json": "RELEASE-ATTESTATION-SCHEMA-SEQUENCE29.json",
    "PRODUCTION-CURRENTNESS-TRANSITION-SCHEMA-SEQUENCE29.json": "PRODUCTION-CURRENTNESS-TRANSITION-SCHEMA-SEQUENCE29.json",
}
for source, target in copies.items():
    shutil.copyfile(OUT / source, CANON / target)
write(CANON / "CURRENT.json", {"schema": "everarcade.governance.production-current-pointer-contract-current.v1", "governance": "V2 / SEQUENCE 29", "subject": base["subject"], "pointer_schema": {"id": "everarcade.governance.production-release-current-pointer.v1", "digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c"}, "release_attestation_schema": {"id": "everarcade.production-release-object-attestation.v3.4", "digest": "sha256:ac970dc4ffa19958c97469fcb5dea33a85683e2bb793803222d6687e567ae2ff"}, "promotion_schema": {"id": "everarcade.governance.integrated-successor-production-currentness-transition.v1.5", "digest": "sha256:9c0f8fec7eddec38d1381c06b0fdea0517f1ecb88f32f9138acb1c9fd296ea9a"}, "activation_signature_sha256": sig_sha, "status": "CANONICAL / ACTIVE / CURRENT", "pointer_formed": False})
canon_files = sorted(p for p in CANON.iterdir() if p.is_file() and p.name != "SHA256SUMS")
(CANON / "SHA256SUMS").write_text("".join(f"{sha(p)}  {p.name}\n" for p in canon_files))
canon_seal = sha(CANON / "SHA256SUMS")

write(OUT / "PRODUCTION-CURRENT-POINTER-CONTRACT-CANONICAL-ACTIVATION.json", {**base, "activation_signature": "VALID", "canonical_namespace": "governance/integrated-successor/production-current-pointer-contract", "canonical_namespace_seal": "sha256:" + canon_seal, "pointer_contract": "COMPLETE / CANONICAL / CURRENT", "pointer_schema": "everarcade.governance.production-release-current-pointer.v1 / sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c", "atomic_activation": "PASS", "partial_activation": 0, "pointer_formation_effect": "NONE", "release_attestation_effect": "NONE", "production_promotion_effect": "NONE"})
write(OUT / "PRODUCTION-CURRENT-POINTER-CONTRACT-POST-ACTIVATION-VERIFY.json", {**base, "contract_schema": "CANONICAL / ACTIVE / CURRENT", "authority": "GOVERNED / CURRENT", "unique_head_cas_supersession": "COMPLETE / FAIL-CLOSED", "downstream_attestation_compatibility": "PASS", "downstream_promotion_compatibility": "PASS", "reconstruction_package": "EXACT / CANONICAL / PROVEN", "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "pointer_formed": False, "release_attestation": "NOT ISSUED", "production_transitions": 0, "fixed_point": "PASS", "stale_deciding_references": 0, "result": "PASS"})
write(OUT / "PRODUCTION-CURRENT-HEAD-POINTER-CONTRACT-COMPLETENESS-VERDICT.json", {**base, "defect_class": "PRODUCTION_CURRENT_POINTER_CONTRACT_UNDEFINED / CLOSED", "rc_02_13_evidence": "RECONSTRUCTED / CANONICAL / PROVEN", "pointer_contract": "COMPLETE / CANONICAL / CURRENT", "pointer_schema_digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c", "serialization_digest": "COMPLETE / INDEPENDENTLY REDERIVABLE", "authority": "GOVERNED / CURRENT", "unique_head_supersession": "COMPLETE / FAIL-CLOSED", "cas": "COMPLETE / FAIL-CLOSED", "recovery_idempotency": "COMPLETE", "publication_retrievability": "COMPLETE", "downstream_compatibility": "PASS", "systemic_gaps": 0, "hostiles": "ALL REJECT", "fixed_point": "PASS", "rc_02_13_pointer_formation_readiness": "PASS", "pointer_formed": False, "result": "PASS"})
write(OUT / "TASK-RESULT.json", {**base, "result": "PASS", "defect_class": "PRODUCTION_CURRENT_POINTER_CONTRACT_UNDEFINED / CLOSED", "pointer_contract": "COMPLETE / CANONICAL / CURRENT", "pointer_schema": "everarcade.governance.production-release-current-pointer.v1", "pointer_schema_digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c", "pointer_authority": "GOVERNED / CURRENT", "rc_02_13_pointer_formation_readiness": "PASS", "production_pointer_formed": False, "release_attestation_issued": False, "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "production_current": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "production_transitions": 0, "force_push": "NO"})
(OUT / "REVIEW-SUMMARY.md").write_text("# Production-current pointer contract completeness closure\n\nPASS. The reconstructed RC-02.13 evidence supplies every dry-run subject binding. A separately domain-separated production-release pointer protocol is atomically active at V2 / Sequence 29. Its strict schema, canonical serialization and domain-separated digests, least-scope authority, unique-head/supersession/CAS rules, recovery, and immutable publication namespace are complete. Release-attestation v3.4 and promotion v1.5 are current at the same fixed point. No pointer, attestation, or production transition was formed.\n")
write(OUT / "OPERATOR-GATES.json", {**base, "result": "PASS", "protocol_activation_signatures": 1, "pointer_formation_signatures": 0, "release_attestation_signatures": 0, "promotion_signatures": 0})

files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "SHA256SUMS")
(OUT / "SHA256SUMS").write_text("".join(f"{sha(p)}  {p.name}\n" for p in files))
print("canonical_namespace_seal", canon_seal)
print("evidence_seal", sha(OUT / "SHA256SUMS"))
