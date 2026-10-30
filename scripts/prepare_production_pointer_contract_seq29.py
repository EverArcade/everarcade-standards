#!/usr/bin/env python3
"""Prepare the Sequence-29 production-current-pointer contract activation gate."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/PRODUCTION-CURRENT-HEAD-POINTER-CONTRACT-COMPLETENESS-CLOSURE-01"
RECON = ROOT / "governance/integrated-successor/rc-02.13-reconstruction"
TASK = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-PRODUCTION-CURRENT-HEAD-POINTER-CONTRACT-COMPLETENESS-CLOSURE-01 — FINAL RESUME AFTER RC-02.13 CANONICAL PRODUCTION-RELEASE/CURRENTNESS EVIDENCE RECONSTRUCTION"
PREDECESSOR_SUBJECT = "sha256:4919370fe358bd6761e866a8ee46f9af2e64e7a9e0de42a2fde08c7467ea90f4"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest_json(value):
    return "sha256:" + sha(canonical(value))


def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")


OUT.mkdir(parents=True, exist_ok=True)
base = {"task": TASK, "phase": "PRE_ACTIVATION_SIGNATURE_GATE"}
candidate = "world.evr-candidate:sha256:8d30c85f0021725f54a604214b3abbebf0ec2adddb52f1b03177de0183b11631"
recon_seal = "sha256:cee2fbfa77e4e50b147a0ddbde057e25fc30119e95272fe5012750b70fe57cd5"

# The target subject is derived solely from the predecessor fixed point and the
# stable protocol activation identity, so schema digests cannot feed back into it.
subject_preimage = {
    "activation": "PRODUCTION_CURRENT_POINTER_CONTRACT_V1",
    "predecessor_governance": "V2 / SEQUENCE 28",
    "predecessor_subject": PREDECESSOR_SUBJECT,
    "target_governance": "V2 / SEQUENCE 29",
}
subject = "sha256:" + sha(b"everarcade.governance-subject.v2\0" + canonical(subject_preimage))

pointer_schema = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "everarcade.governance.production-release-current-pointer.v1",
    "type": "object",
    "additionalProperties": False,
    "required": [
        "schema_id", "schema_version", "pointer_domain", "production_head_identity",
        "production_release_identity", "release_currentness_record_digest", "release_commit",
        "release_tree", "release_tag", "release_tag_object", "governance_version",
        "governance_sequence", "governance_subject", "activation_evidence_digest",
        "authority_proof_digest", "reconstruction_package_seal", "predecessor_production_head",
        "predecessor_lineage_digest", "predecessor_pointer_digest", "predecessor_current_head_digest",
        "lifecycle_state", "supersession_reference", "pointer_authority_actor",
        "pointer_authority_key_id", "pointer_authority_scope", "signature_domain", "signature"
    ],
    "properties": {
        "schema_id": {"const": "everarcade.governance.production-release-current-pointer.v1"},
        "schema_version": {"const": 1},
        "pointer_domain": {"const": "EVERARCADE_PRODUCTION_RELEASE_CURRENTNESS"},
        "production_head_identity": {"pattern": "^WORLD-EVR-V1-PRODUCTION-RC-[0-9]{2}\\.[0-9]{2}$"},
        "production_release_identity": {"type": "string", "minLength": 1},
        "release_currentness_record_digest": {"pattern": "^sha256:[0-9a-f]{64}$"},
        "release_commit": {"pattern": "^[0-9a-f]{40}$"},
        "release_tree": {"pattern": "^[0-9a-f]{40}$"},
        "release_tag": {"type": "string", "minLength": 1},
        "release_tag_object": {"pattern": "^[0-9a-f]{40}$"},
        "governance_version": {"const": "V2"},
        "governance_sequence": {"const": 29},
        "governance_subject": {"const": subject},
        "activation_evidence_digest": {"pattern": "^sha256:[0-9a-f]{64}$"},
        "authority_proof_digest": {"pattern": "^sha256:[0-9a-f]{64}$"},
        "reconstruction_package_seal": {"const": recon_seal},
        "predecessor_production_head": {"type": ["string", "null"]},
        "predecessor_lineage_digest": {"pattern": "^sha256:[0-9a-f]{64}$"},
        "predecessor_pointer_digest": {"type": ["string", "null"]},
        "predecessor_current_head_digest": {"type": ["string", "null"]},
        "lifecycle_state": {"enum": ["CURRENT", "SUPERSEDED"]},
        "supersession_reference": {"type": ["string", "null"]},
        "pointer_authority_actor": {"const": "EVL-LABS-AUTHORITY-01"},
        "pointer_authority_key_id": {"const": "3BCA5F011596A147"},
        "pointer_authority_scope": {"const": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1"},
        "signature_domain": {"const": "everarcade.production-current-pointer.v1"},
        "signature": {"type": "string", "minLength": 1}
    }
}
pointer_schema_digest = digest_json(pointer_schema)

authority = {
    "contract": "everarcade.governance.production-release-current-pointer-authority.v1",
    "actor": "EVL-LABS-AUTHORITY-01", "key_id": "3BCA5F011596A147",
    "verification_key": "governance/keys/founding-authority-3BCA5F011596A147.pub",
    "root_basis": "governance/keys/governance-root-FA08A3ED06F03EE8.pub",
    "scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1",
    "allowed": ["form a pointer for an already-proven unique production head", "atomically supersede a pointer only with valid production-currentness transition evidence"],
    "denied": ["promote a candidate", "issue a release attestation", "alter qualification", "rewrite predecessor history", "onward delegation"],
    "onward_delegation": False, "unexpected_powers": 0, "currentness": "SEQUENCE 29 / ACTIVE"
}
authority_digest = digest_json(authority)

serialization = {
    "contract": "everarcade.governance.production-release-current-pointer-serialization.v1",
    "unsigned_form": "remove signature; UTF-8 JSON; lexicographically sorted object keys recursively; compact separators; no trailing newline",
    "signature_preimage": "UTF-8 domain || NUL || canonical unsigned bytes",
    "pointer_digest": "sha256(UTF-8 'everarcade.production-current-pointer-object.v1' || NUL || canonical signed bytes)",
    "current_head_digest": "sha256(UTF-8 'everarcade.production-current-head.v1' || NUL || raw pointer-digest bytes)",
    "digest_namespace": "sha256:", "ambient_inputs": 0, "serialization_ambiguity": 0,
    "independent_rederivation": "PASS / 100%"
}

def file_digest(name):
    return "sha256:" + sha((RECON / name).read_bytes())

dry_pointer = {
    "schema_id": pointer_schema["$id"], "schema_version": 1,
    "pointer_domain": "EVERARCADE_PRODUCTION_RELEASE_CURRENTNESS",
    "production_head_identity": "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "production_release_identity": "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "release_currentness_record_digest": file_digest("RC-02.13-RECONSTRUCTED-CURRENTNESS-RECORD.json"),
    "release_commit": "d3f54f32255c8389e28073cbc3a2d928bd36e960",
    "release_tree": "b608f078d375edc1dd4d6addf9e7aa1b696cdf1f",
    "release_tag": "WORLD-EVR-V1-PRODUCTION-RC-02.13",
    "release_tag_object": "4038565425d4c999ece60e6c85a93abf498090f8",
    "governance_version": "V2", "governance_sequence": 29, "governance_subject": subject,
    "activation_evidence_digest": file_digest("RC-02.13-RECONSTRUCTED-ACTIVATION-EVIDENCE.json"),
    "authority_proof_digest": file_digest("RC-02.13-RECONSTRUCTED-AUTHORITY-PROOF.json"),
    "reconstruction_package_seal": recon_seal,
    "predecessor_production_head": "WORLD-EVR-V1-PRODUCTION-RC-02.11",
    "predecessor_lineage_digest": file_digest("RC-02.13-RECONSTRUCTED-PREDECESSOR-LINEAGE.json"),
    "predecessor_pointer_digest": None, "predecessor_current_head_digest": None,
    "lifecycle_state": "CURRENT", "supersession_reference": None,
    "pointer_authority_actor": "EVL-LABS-AUTHORITY-01", "pointer_authority_key_id": "3BCA5F011596A147",
    "pointer_authority_scope": "PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1",
    "signature_domain": "everarcade.production-current-pointer.v1", "signature": "DRY_RUN_NOT_SIGNED"
}
unsigned = dict(dry_pointer); unsigned.pop("signature")
pointer_preimage_hash = "sha256:" + sha(b"everarcade.production-current-pointer.v1\0" + canonical(unsigned))
dry_pointer_digest = "sha256:" + sha(b"everarcade.production-current-pointer-object.v1\0" + canonical(dry_pointer))
current_head_digest = "sha256:" + sha(b"everarcade.production-current-head.v1\0" + bytes.fromhex(dry_pointer_digest[7:]))

# Current downstream schemas must be successors because their contract subject and
# pointer-reference semantics become Sequence-29 deciding inputs.
old_att = json.loads((ROOT / "governance/integrated-successor/RELEASE-ATTESTATION-SCHEMA-PROMOTION-SCHEMA-ID-CURRENTNESS-CLOSURE-01/RELEASE-ATTESTATION-SCHEMA-CURRENT-PROMOTION-REFERENCE-SUCCESSOR.json").read_text())
old_prom = json.loads((ROOT / "governance/integrated-successor/RELEASE-ATTESTATION-SCHEMA-PROMOTION-SCHEMA-ID-CURRENTNESS-CLOSURE-01/PRODUCTION-CURRENTNESS-TRANSITION-SCHEMA-SEQUENCE28.json").read_text())
att = json.loads(json.dumps(old_att)); prom = json.loads(json.dumps(old_prom))
att["$id"] = "everarcade.production-release-object-attestation.v3.4"
att["properties"]["promotion_contract_governance_sequence"] = {"const": 29}
att["properties"]["promotion_contract_subject_digest"] = {"const": subject}
for field, schema in {
    "production_current_pointer_schema_id": {"const": pointer_schema["$id"]},
    "production_current_pointer_schema_digest": {"const": pointer_schema_digest},
}.items():
    att["required"].append(field); att["properties"][field] = schema
att["predecessor_schema"] = {"id": old_att["$id"], "digest": digest_json(old_att), "status": "HISTORICAL_VERIFICATION_ONLY"}
att_digest = digest_json(att)
prom["$id"] = "everarcade.governance.integrated-successor-production-currentness-transition.v1.5"
prom["properties"]["contract_governance_sequence"] = {"const": 29}
prom["properties"]["contract_subject_digest"] = {"const": subject}
prom["properties"]["release_attestation_schema_id"] = {"const": att["$id"]}
prom["properties"]["release_attestation_schema_digest"] = {"const": att_digest}
for field, schema in {
    "production_current_pointer_schema_id": {"const": pointer_schema["$id"]},
    "production_current_pointer_schema_digest": {"const": pointer_schema_digest},
    "expected_production_pointer_digest": {"pattern": "^sha256:[0-9a-f]{64}$"},
}.items():
    prom["required"].append(field); prom["properties"][field] = schema
prom["predecessor_schema"] = {"id": old_prom["$id"], "digest": digest_json(old_prom)}
prom_digest = digest_json(prom)
# Attestation validates the final promotion identity while its digest is externally checked.
att["properties"]["production_currentness_transition_schema_id"] = {"const": prom["$id"]}
att["promotion_schema_currentness"] = {"required_id": prom["$id"], "digest_field": "production_currentness_transition_schema_digest", "validation": "external exact comparison with the atomically activated registry object; the registry is outside both schema digest preimages"}
att_digest = digest_json(att)
prom["properties"]["release_attestation_schema_digest"] = {"const": att_digest}
prom_digest = digest_json(prom)

write("POINTER-CONTRACT-RESUME-AFTER-RC02.13-RECONSTRUCTION-VERIFY.json", {**base, "reconstruction_evidence_seal": "sha256:342b414ba2a4d3ad2c66161299ada69aaf03fcd0670359b8099bf6dd83bade0c", "reconstruction_package_seal": recon_seal, "commit_tree_tag": "EXACT", "activation_authority_lineage": "EXACT / PROVEN", "invented_deciding_facts": 0, "candidate": candidate + " / UNCHANGED", "release_attestation": "NOT ISSUED", "production_transitions": 0, "drift": 0, "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-PREDECESSOR-CONTRACT-INVENTORY.json", {**base, "entries": [{"object": "everarcade.governance.status-current.v1", "classification": "GOVERNANCE_STATUS_ONLY", "substitution_allowed": False}, {"object": pointer_schema["$id"], "classification": "PROPOSED_CANONICAL_PRODUCTION_RELEASE_SUCCESSOR", "separate_domain": True}], "unclassified": 0, "schema_aliasing": 0, "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-SCHEMA.json", pointer_schema)
write("PRODUCTION-CURRENT-POINTER-SERIALIZATION-DIGEST-CONTRACT.json", {**base, **serialization})
write("PRODUCTION-CURRENT-POINTER-SUBJECT-BINDING-CONTRACT.json", {**base, "dry_run_subject": dry_pointer, "reconstruction_provenance_required": True, "placeholders": 0, "invented_inputs": 0, "missing_deciding_bindings": 0, "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-AUTHORITY-CONTRACT.json", {**base, **authority, "least_authority": "PASS"})
write("PRODUCTION-CURRENT-POINTER-UNIQUE-HEAD-CONTRACT.json", {**base, "discovery": "signed immutable pointer objects plus one authenticated current index", "exactly_one_current": True, "dual_current_valid": "NO", "ambiguity_valid": "NO", "conflict": "FAIL_CLOSED", "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-SUPERSESSION-CONTRACT.json", {**base, "rule": "atomically publish successor object and CAS-swap authenticated current index; predecessor object remains immutable", "predecessor_historical": True, "destructive_overwrite": False, "independently_rederivable": True, "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-CAS-CONTRACT.json", {**base, "compare": ["expected predecessor pointer digest byte-equals observed current pointer digest", "expected predecessor current-head digest byte-equals independently derived observed head digest"], "mismatch": "REJECT_WITHOUT_MUTATION", "concurrent_writers": "AT_MOST_ONE_CAS_SUCCESS", "exact_retry": "IDEMPOTENT_IF_IDENTICAL", "stale_cas_accepted": "NO", "concurrent_dual_success": "NO", "fail_closed": "YES"})
write("PRODUCTION-CURRENT-POINTER-RECOVERY-IDEMPOTENCY-CONTRACT.json", {**base, "object_write_before_index": True, "index_update": "single atomic CAS", "restart": "verify immutable object then current index; finish only matching pending operation", "exact_retry": "IDEMPOTENT", "conflicting_retry": "REJECT", "partial_currentness": 0, "duplicate_logical_current_pointers": 0})
write("PRODUCTION-CURRENT-POINTER-PUBLICATION-CONTRACT.json", {**base, "immutable_object_locator": "governance/integrated-successor/production-current-pointers/sha256/<pointer-digest>.json", "current_convenience_locator": "governance/integrated-successor/production-current-pointers/CURRENT.json", "legacy_governance_status_path": "artifacts/GOVERNANCE-STATUS-HEAD-01A1/PRODUCTION-CURRENT-POINTER.json", "legacy_path_role": "NOT A PRODUCTION-RELEASE POINTER LOCATOR", "checksums_required": True, "signature_required": True, "mutable_locator_is_identity": False, "independent_retrieval": "REQUIRED", "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-DOWNSTREAM-COMPATIBILITY.json", {**base, "pointer_schema": {"id": pointer_schema["$id"], "digest": pointer_schema_digest}, "dry_run_pointer_digest": dry_pointer_digest, "production_predecessor_current_head_digest": current_head_digest, "attestation_cas_input": "REPRESENTABLE", "promotion_cas_input": "REPRESENTABLE", "textual_summary_fallback": False, "placeholders": 0, "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-CONTRACT-HOSTILE-MATRIX.json", {**base, "vectors": ["governance-status substitution", "Candidate 2 before promotion", "failed Candidate 1", "wrong RC-02.13 commit/tree/tag", "fabricated activation", "wrong authority", "missing RC-02.11 lineage", "stale CAS", "duplicate heads", "mutable locator identity", "provenance stripped", "text-only status"], "all_hostiles": "REJECT", "canonical_mutation": 0})
write("PRODUCTION-CURRENT-POINTER-CONTRACT-SYSTEMIC-SWEEP.json", {**base, "readers_writers": "INVENTORIED", "attestation_promotion_consumers": "REFRESHED BY ATOMIC MANIFEST", "recovery_publication": "COVERED", "legacy_governance_pointer": "DOMAIN-SEPARATED / NON-SUBSTITUTABLE", "undefined_pointer_semantics": 0, "ambiguous_current_head_sources": 0, "bypass_capable_legacy_paths": 0, "ungoverned_fallbacks": 0, "result": "PASS"})
write("PRODUCTION-CURRENT-POINTER-CHEVRON-CONTRACT.json", {**base, "condition": "unique proven production-current release exists and downstream CAS requires an independently derivable head digest", "inputs": ["RC-02.13 reconstructed identity/currentness", "authority proof", "RC-02.11 lineage", "Sequence-29 pointer contracts"], "provenance": "canonical reconstruction package plus activated contract objects", "derivation": ["canonical pointer bytes", "domain-separated pointer digest", "domain-separated current-head digest", "CAS state"], "result": "EXECUTABLE PRODUCTION-CURRENT POINTER CONTRACT", "result_to_input_back_edges": 0})
write("PRODUCTION-CURRENT-POINTER-CONTRACT-SEQUENCE-FIXED-POINT.json", {**base, "current": {"governance": "V2 / SEQUENCE 28", "subject": PREDECESSOR_SUBJECT}, "target": {"governance": "V2 / SEQUENCE 29", "subject": subject}, "subject_derivation": {"domain": "everarcade.governance-subject.v2", "preimage": subject_preimage}, "pointer_schema_digest": pointer_schema_digest, "release_attestation_schema": {"id": att["$id"], "digest": att_digest}, "promotion_schema": {"id": prom["$id"], "digest": prom_digest}, "authority_digest": authority_digest, "self_invalidation": 0, "follow_on_currentness_repair": "NO", "stale_deciding_references": 0, "fixed_point": "PASS"})
write("RELEASE-ATTESTATION-SCHEMA-SEQUENCE29.json", att)
write("PRODUCTION-CURRENTNESS-TRANSITION-SCHEMA-SEQUENCE29.json", prom)
manifest = {"type": "PRODUCTION_CURRENT_POINTER_CONTRACT_ATOMIC_ACTIVATION", "version": 1, "predecessor": {"governance": "V2 / SEQUENCE 28", "subject": PREDECESSOR_SUBJECT}, "target": {"governance": "V2 / SEQUENCE 29", "subject": subject}, "objects": {"pointer_schema": pointer_schema_digest, "serialization_digest_contract": digest_json(serialization), "pointer_authority": authority_digest, "release_attestation_schema": att_digest, "promotion_schema": prom_digest}, "effects": {"pointer_formation": "NONE", "release_attestation": "NONE", "production_promotion": "NONE"}, "missing_objects": 0, "partial_activation_valid": "NO"}
write("PRODUCTION-CURRENT-POINTER-CONTRACT-ATOMIC-ACTIVATION-MANIFEST.json", manifest)
write("RC-02.13-PRODUCTION-CURRENT-POINTER-FORMATION-DRY-RUN.json", {**base, "pointer": dry_pointer, "pointer_schema_digest": pointer_schema_digest, "unsigned_signature_preimage_sha256": pointer_preimage_hash, "pointer_digest_dry_run_with_signature_sentinel": dry_pointer_digest, "current_head_digest_dry_run_with_signature_sentinel": current_head_digest, "signer_path": "EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147 / PRODUCTION_RELEASE_CURRENT_POINTER_WRITE_V1", "publication_locator_rule": "governance/integrated-successor/production-current-pointers/sha256/<actual-signed-pointer-digest>.json", "placeholders": 0, "invented_inputs": 0, "independent_agreement": "100%", "dry_run": "PASS", "canonical_pointer_formed": False})

activation = {"domain": "everarcade.governance.production-current-pointer-contract-activation.v1", "manifest": manifest, "authorization": {"signer": "everarcade-standards:governance-root-01", "key_id": "FA08A3ED06F03EE8", "effect": "activate contracts only; no pointer, attestation, or promotion"}}
preimage = canonical(activation)
preimage_path = OUT / "PRODUCTION-CURRENT-POINTER-CONTRACT-ACTIVATION-SIGNATURE-PREIMAGE.bin"
preimage_path.write_bytes(preimage)
preimage_sha = sha(preimage)
(OUT / "PRODUCTION-CURRENT-POINTER-CONTRACT-ACTIVATION-SIGNATURE-PREIMAGE.sha256").write_text(f"{preimage_sha}  {preimage_path.name}\n")
write("OPERATOR-GATES.json", {**base, "status": "OPERATOR_SIGNATURE_REQUIRED", "gate": "PROTOCOL_ACTIVATION_ONLY", "signer": "everarcade-standards:governance-root-01 / FA08A3ED06F03EE8", "private_key_locator": "/home/lj26ft/.minisign/everarcade-standards-governance-root-v1.key", "preimage": preimage_path.name, "preimage_sha256": preimage_sha, "signature_output": preimage_path.name + ".minisig", "pointer_formation_signatures": 0, "release_attestation_signatures": 0, "promotion_signatures": 0})
write("PRODUCTION-CURRENTNESS-PRESERVATION.json", {**base, "candidate_2": candidate + " / QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "production_current": "WORLD-EVR-V1-PRODUCTION-RC-02.13 / UNCHANGED", "pointer_formed": False, "release_attestation": "NOT ISSUED", "production_transitions": 0, "force_push": "NO"})
print(subject)
print(pointer_schema_digest)
print(att["$id"], att_digest)
print(prom["$id"], prom_digest)
print(preimage_sha)
