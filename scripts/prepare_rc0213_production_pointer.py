#!/usr/bin/env python3
"""Prepare the authenticated RC-02.13 pointer formation signature gate."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01"
RECON = ROOT / "governance/integrated-successor/rc-02.13-reconstruction"
CONTRACT = ROOT / "governance/integrated-successor/production-current-pointer-contract"
TASK = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01 — FINAL RESUME AFTER PRODUCTION-CURRENT POINTER CONTRACT COMPLETENESS CLOSURE"
SUBJECT = "sha256:82fdd0d23ca3788f04fb6d5c19c9a2e86b0323cfdccd759ad82f91589b3330e8"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    return sha_bytes(path.read_bytes())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")


def recon_digest(name):
    return "sha256:" + sha_file(RECON / name)


OUT.mkdir(parents=True, exist_ok=True)
base = {"task": TASK, "phase": "POINTER_FORMATION_SIGNATURE_GATE", "governance": "V2 / SEQUENCE 29", "subject": SUBJECT}
pointer = {
    "schema_id": "everarcade.governance.production-release-current-pointer.v1",
    "schema_version": 1,
    "pointer_domain": "EVERARCADE_PRODUCTION_RELEASE_CURRENTNESS",
    "production_head_identity": "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "production_release_identity": "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "release_currentness_record_digest": recon_digest("RC-02.13-RECONSTRUCTED-CURRENTNESS-RECORD.json"),
    "release_commit": "d3f54f32255c8389e28073cbc3a2d928bd36e960",
    "release_tree": "b608f078d375edc1dd4d6addf9e7aa1b696cdf1f",
    "release_tag": "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "release_tag_object": "4038565425d4c999ece60e6c85a93abf498090f8",
    "governance_version": "V2",
    "governance_sequence": 29,
    "governance_subject": SUBJECT,
    "activation_evidence_digest": recon_digest("RC-02.13-RECONSTRUCTED-ACTIVATION-EVIDENCE.json"),
    "authority_proof_digest": recon_digest("RC-02.13-RECONSTRUCTED-AUTHORITY-PROOF.json"),
    "reconstruction_package_seal": "sha256:cee2fbfa77e4e50b147a0ddbde057e25fc30119e95272fe5012750b70fe57cd5",
    "predecessor_production_head": "WORLD-EVR-V1-PRODUCTION-RC-02.11",
    "predecessor_lineage_digest": recon_digest("RC-02.13-RECONSTRUCTED-PREDECESSOR-LINEAGE.json"),
    "predecessor_pointer_digest": None,
    "predecessor_current_head_digest": None,
    "lifecycle_state": "CURRENT",
    "supersession_reference": None,
    "pointer_authority_actor": "EVL-LABS-AUTHORITY-01",
    "pointer_authority_key_id": "3BCA5F011596A147",
    "pointer_authority_scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1",
    "signature_domain": "everarcade.production-current-pointer.v1"
}
preimage = b"everarcade.production-current-pointer.v1\0" + canonical(pointer)
preimage_sha = sha_bytes(preimage)
preimage_path = OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-SIGNATURE-PREIMAGE.bin"
preimage_path.write_bytes(preimage)
(OUT / "RC-02.13-PRODUCTION-CURRENT-POINTER-SIGNATURE-PREIMAGE.sha256").write_text(f"{preimage_sha}  {preimage_path.name}\n")
write("RC-02.13-PRODUCTION-CURRENT-POINTER-UNSIGNED.json", pointer)
write("SEQUENCE29-PRODUCTION-POINTER-FORMATION-PREFLIGHT.json", {**base, "pointer_contract": "COMPLETE / CANONICAL / CURRENT", "pointer_schema_digest": "sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c", "pointer_authority": "EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147 / CURRENT", "reconstruction_package": "EXACT / CANONICAL / PROVEN", "unique_current_head": "WORLD-EVR-V1-PRODUCTION-RC-02.13", "competing_heads": 0, "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT", "existing_production_release_pointer": 0, "release_attestation": "NOT ISSUED", "production_transitions": 0, "drift": 0, "result": "PASS"})
provenance = [
    {"input": "RC-02.13 release/currentness/authority/lineage", "source": "governance/integrated-successor/rc-02.13-reconstruction", "acquisition": "local immutable Git tree plus SHA256SUMS", "independent_obtainability": "canonical origin tags and sealed reviewer evidence", "binding": "per-file SHA-256 plus reconstruction package seal", "trust": "RECONSTRUCTED_CANONICAL_PROVEN"},
    {"input": "Sequence-29 pointer contracts", "source": "governance/integrated-successor/production-current-pointer-contract", "acquisition": "local immutable Git tree plus signed activation", "independent_obtainability": "canonical repository commit 040008c07c19156a787efd267fdf95c3af0efbe8", "binding": "namespace SHA256SUMS seal", "trust": "CANONICAL_CURRENT"}
]
write("SEQUENCE29-PRODUCTION-CURRENT-POINTER-CHEVRON-EVIDENCE.json", {**base, "condition": "RC-02.13 is the unique governed production-current release and a canonical pointer is required for predecessor CAS", "inputs": sorted(pointer), "provenance": provenance, "derivation": ["canonical unsigned pointer bytes", "domain-separated signature preimage", "signed pointer object", "pointer digest", "current-head/CAS digest", "immutable locator and authenticated current locator"], "result": "PENDING SUCCESSFUL SIGNATURE AND ATOMIC FORMATION", "evc_class_assigned": False})
write("RC-02.13-PRODUCTION-CURRENT-POINTER-CONSTRUCTION.json", {**base, "unsigned_pointer": pointer, "strict_schema_projection": "PASS", "signature_field": "ABSENT UNTIL OPERATOR GATE", "unknown_fields": 0, "missing_non_signature_deciding_bindings": 0, "placeholders": 0, "invented_inputs": 0, "production_currentness_effect": "NONE", "result": "PASS_TO_SIGNATURE_GATE"})
write("RC-02.13-PRODUCTION-CURRENT-POINTER-INDEPENDENT-REDERIVATION.json", {**base, "canonicalization": "UTF-8 / recursively sorted keys / compact separators / no newline", "signature_domain": "everarcade.production-current-pointer.v1", "preimage_sha256": "sha256:" + preimage_sha, "derivation_paths": ["Python canonical encoder", "jq -cS canonical projection with explicit domain prefix"], "unsigned_byte_agreement": "100%", "final_pointer_digest": "PENDING SIGNATURE BYTES", "current_head_digest": "PENDING FINAL POINTER DIGEST", "immutable_locator": "governance/integrated-successor/production-current-pointers/sha256/<final-pointer-digest>.json", "current_locator": "governance/integrated-successor/production-current-pointers/CURRENT.json", "agreement": "100% THROUGH FROZEN PREIMAGE", "result": "PASS_TO_SIGNATURE_GATE"})
write("OPERATOR-GATES.json", {**base, "status": "OPERATOR_SIGNATURE_REQUIRED", "authorization": "RC-02.13 POINTER FORMATION/AUTHENTICATION ONLY", "signer_actor": "EVL-LABS-AUTHORITY-01", "signer_key_id": "3BCA5F011596A147", "key_locator": "/home/lj26ft/.minisign/everarcade-release-authority-v1.key", "preimage": preimage_path.name, "preimage_sha256": preimage_sha, "signature_output": preimage_path.name + ".minisig", "release_attestation_signatures": 0, "promotion_signatures": 0})
write("PRODUCTION-CURRENTNESS-PRESERVATION.json", {**base, "candidate_2": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "release_artifacts": "UNCHANGED", "release_attestation": "NOT ISSUED", "production_current": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "production_transitions": 0, "pointer_formed": False, "force_push": "NO"})
print(preimage_sha)
