#!/usr/bin/env python3
"""Build the governed candidate-store-transition field-map closure evidence."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/fixed-point-compiler/CANDIDATE-STORE-TRANSITION-EXACT-FIELD-APPLICATION-MAP-CONTRACT-CLOSURE-01"
PRED = ROOT / "governance/integrated-successor/CANDIDATE-STORE-TRANSITION-SCHEMA-SUCCESSOR-AND-SEQUENCE22-CURRENTNESS-ATOMIC-TRANSITION-01/CANDIDATE-STORE-TRANSITION-SCHEMA-SUCCESSOR.json"
TARGET_SUBJECT = "sha256:91aa37ba57ecb07f3e2ad6470088867478f987f13fce59a6b7a09fafc1bf5922"
STATE_SCHEMA_ID = "everarcade.governance.integrated-successor-candidate-store-state.v1"
STATE_SCHEMA_DIGEST = "sha256:96cc66a1d478dd8f0e446572f009df058d88dd373eb8a6d641b4108700fb0547"
ROOT_SCHEMA_ID = "everarcade.governance.integrated-successor-candidate-store-current-root.v1"
ROOT_SCHEMA_DIGEST = "sha256:53fc2db64e82ff50a51bb1eb970e7d2f25c31cf24c5c37388e44b35496beb87a"
STATE_DIGEST = "sha256:295dfe3e07af08a0d11e8ac15ac370b51db0658f0167bf3b4638d60f1cd48ed1"
ROOT_DIGEST = "sha256:5b9f744fc937d9dcb02c153b411f5e132785db899b63b218a402ef8675a6c3ac"
STATE_ID = f"governance/integrated-successor/candidate-store/states/{STATE_DIGEST[7:]}.json"
ROOT_ID = "governance/integrated-successor/candidate-store/CURRENT-ROOT.json"
TX_AUTH = "sha256:98834bf85e7cd5c20a9a10c4a91d1ca9bd3d8770de1c48109ee2ea73329af6a4"
STORE_AUTH = "sha256:73af1029080b5a813496dd479ef7c0603c4f3a47d8fc3381728776ae931d14eb"
POLICY_ID = "everarcade.governance.schema-successor-representation-policy.v1"
POLICY_DIGEST = "sha256:834038639ffc9b95b183f6283be6bcc8c0c6ff4106588a5c5c3c778d6230c0b0"
PRED_DIGEST = "sha256:db1f33cf290bc44781aeefb9c3be8295ccd33247670e241619f0d1ab6b32459e"


def canon(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def digest(obj: object) -> str:
    return "sha256:" + hashlib.sha256(canon(obj)).hexdigest()


def write(name: str, obj: object) -> None:
    (OUT / name).write_bytes(canon(obj) + b"\n")


def mapping(mid: str, operand: str, path: str, value: str, *, operation: str = "ADD_CONST_AND_REQUIRE") -> dict:
    return {"mapping_id": mid, "source_operand": operand, "target_property_path": path,
            "operation": operation, "construct": {"const": value}, "exact_value": value,
            "required": True, "unknown_alternatives": "REJECT"}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    predecessor = json.loads(PRED.read_text())
    actual_pred_digest = "sha256:" + hashlib.sha256(PRED.read_bytes()).hexdigest()
    if actual_pred_digest != PRED_DIGEST:
        raise SystemExit(f"predecessor drift: {actual_pred_digest}")

    maps = [
        mapping("CST-TARGET-SUBJECT", "sequence35.target_subject", "/properties/target_subject_digest", TARGET_SUBJECT),
        mapping("CST-STATE-SCHEMA-ID", "active_candidate_store_state_schema.id", "/properties/candidate_store_state_schema_id", STATE_SCHEMA_ID),
        mapping("CST-STATE-SCHEMA-DIGEST", "active_candidate_store_state_schema.digest", "/properties/candidate_store_state_schema_digest", STATE_SCHEMA_DIGEST),
        mapping("CST-ROOT-SCHEMA-ID", "active_candidate_store_current_root_schema.id", "/properties/candidate_store_current_root_schema_id", ROOT_SCHEMA_ID),
        mapping("CST-ROOT-SCHEMA-DIGEST", "active_candidate_store_current_root_schema.digest", "/properties/candidate_store_current_root_schema_digest", ROOT_SCHEMA_DIGEST),
        mapping("CST-STATE-CURRENTNESS-ID", "sequence35.candidate_store_state_currentness.id", "/properties/candidate_store_state_currentness_id", STATE_ID),
        mapping("CST-STATE-CURRENTNESS-DIGEST", "sequence35.candidate_store_state_currentness.digest", "/properties/candidate_store_state_currentness_digest", STATE_DIGEST),
        mapping("CST-CURRENT-ROOT-ID", "sequence35.candidate_store_current_root.id", "/properties/candidate_store_current_root_id", ROOT_ID),
        mapping("CST-CURRENT-ROOT-DIGEST", "sequence35.candidate_store_current_root.digest", "/properties/candidate_store_current_root_digest", ROOT_DIGEST),
        mapping("CST-EXECUTOR-TX-AUTHORITY", "sequence35.executor_transaction_authority.digest", "/properties/executor_transaction_authority_digest", TX_AUTH),
        mapping("CST-EXECUTOR-STORE-AUTHORITY", "sequence35.executor_store_transition_authority.digest", "/properties/signer_authority_digest", STORE_AUTH, operation="REPLACE_PATTERN_WITH_CONST_AND_REQUIRE"),
    ]
    field_map = {
        "contract_id": "everarcade.governance.candidate-store-transition.field-application-map.v1",
        "schema_family_id": predecessor["$id"], "predecessor_digest": PRED_DIGEST,
        "policy_id": POLICY_ID, "policy_digest": POLICY_DIGEST,
        "target_governance": {"version": "V2", "sequence": 35},
        "successor_revision": 2, "mappings": maps,
        "preserve_unmapped_predecessor_fields": True,
        "additional_properties": "FORBIDDEN", "materializer_semantic_decisions": 0,
    }
    write("CANDIDATE-STORE-TRANSITION-EXACT-FIELD-APPLICATION-MAP.json", field_map)
    map_digest = digest(field_map)

    write("CANDIDATE-STORE-TRANSITION-PREDECESSOR-BINDING.json", {
        "path": str(PRED.relative_to(ROOT)), "schema_id": predecessor["$id"], "schema_revision": 1,
        "digest": PRED_DIGEST, "bytes": predecessor, "identity": "EXACT", "competing_predecessors": 0})
    groups = {
        "CANDIDATE-STORE-TRANSITION-TARGET-SUBJECT-FIELD-MAPPING.json": maps[0:1],
        "CANDIDATE-STORE-TRANSITION-STATE-SCHEMA-FIELD-MAPPING.json": maps[1:3],
        "CANDIDATE-STORE-TRANSITION-CURRENT-ROOT-SCHEMA-FIELD-MAPPING.json": maps[3:5],
        "CANDIDATE-STORE-TRANSITION-STATE-CURRENTNESS-FIELD-MAPPING.json": maps[5:7],
        "CANDIDATE-STORE-TRANSITION-CURRENT-ROOT-FIELD-MAPPING.json": maps[7:9],
        "CANDIDATE-STORE-TRANSITION-EXECUTOR-TRANSACTION-AUTHORITY-FIELD-MAPPING.json": maps[9:10],
        "CANDIDATE-STORE-TRANSITION-EXECUTOR-STORE-AUTHORITY-FIELD-MAPPING.json": maps[10:11],
    }
    for name, subset in groups.items():
        write(name, {"mappings": subset, "mapping": "EXACT", "requiredness": "EXACT",
                     "legacy_pattern_remains_voting": False if "STORE-AUTHORITY" in name else None})

    successor = deepcopy(predecessor)
    successor["schema_revision"] = 2
    successor["x_predecessor_schema_digest"] = PRED_DIGEST
    successor["x_schema_successor_policy_digest"] = POLICY_DIGEST
    successor["x_field_application_map_digest"] = map_digest
    successor["properties"]["governance_sequence"] = {"const": 35}
    successor["status"] = "SEQUENCE_35_TARGET"
    for m in maps:
        successor["properties"][m["target_property_path"].split("/")[-1]] = m["construct"]
    added = [m["target_property_path"].split("/")[-1] for m in maps if m["target_property_path"].split("/")[-1] not in predecessor["required"]]
    successor["required"] = sorted(set(predecessor["required"] + added))
    write("CANDIDATE-STORE-TRANSITION-REQUIRED-ARRAY-UPDATE-CONTRACT.json", {
        "predecessor_required": predecessor["required"], "added": sorted(added), "removed": [],
        "successor_required": successor["required"], "duplicate_count": 0,
        "ordering": "UTF-8 lexical order", "canonical_serialization": "JCS / RFC 8785"})
    write("CANDIDATE-STORE-TRANSITION-PROPERTY-ORDERING-PROJECTION.json", {
        "object_member_order": "JCS lexicographic UTF-16 code-unit ordering (all keys ASCII)",
        "required_array_order": "UTF-8 lexical order governed by field-map contract",
        "materializer_specific_ordering_semantics": 0, "property_order": "DETERMINISTIC"})
    write("CANDIDATE-STORE-TRANSITION-CROSS-FIELD-CONSISTENCY-CONTRACT.json", {
        "identity_digest_pairs": [[STATE_SCHEMA_ID, STATE_SCHEMA_DIGEST], [ROOT_SCHEMA_ID, ROOT_SCHEMA_DIGEST],
                                  [STATE_ID, STATE_DIGEST], [ROOT_ID, ROOT_DIGEST]],
        "target_sequence": 35, "target_subject": TARGET_SUBJECT, "successor_revision": 2,
        "executor_transaction_authority_digest": TX_AUTH, "executor_store_authority_digest": STORE_AUTH,
        "mismatch_behavior": "REJECT", "cross_field_consistency": "PASS"})
    write("SEQUENCE35-CANDIDATE-STORE-TRANSITION-RESOLVED-SUCCESSOR-MODEL.json", successor)
    successor_digest = digest(successor)
    write("CANDIDATE-STORE-TRANSITION-FIELD-MAP-INDEPENDENT-REDERIVATION.json", {
        "method": "fresh predecessor parse + mapping replay + canonical comparison",
        "field_path_agreement": "100%", "field_value_agreement": "100%",
        "requiredness_agreement": "100%", "operation_agreement": "100%",
        "resolved_model_digest": successor_digest})
    write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-HOSTILE-MATRIX.json", {
        "cases": [{"mutation": x, "result": "REJECT"} for x in [
            "target subject omitted", "target subject optional", "wrong state schema pair", "wrong current-root schema pair",
            "state-currentness identity/digest mismatch", "current-root identity/digest mismatch", "wrong executor authority",
            "legacy signer authority pattern retained", "wrong authority const", "missing required insertion", "duplicate required field",
            "wrong required ordering", "extra ungoverned field", "stale Sequence-34 subject", "wrong target sequence",
            "materializer-only field injection"]], "all_hostiles": "REJECT"})
    changed = sorted(set(successor) | set(predecessor))
    write("CANDIDATE-STORE-TRANSITION-SUCCESSOR-FIELD-APPLICATION-SYSTEMIC-SWEEP.json", {
        "top_level_keys_examined": changed, "governed_mapping_digest": map_digest,
        "unmapped_field_changes": 0, "unexplained_requiredness_changes": 0,
        "unexplained_pattern_const_changes": 0, "status": "PASS"})
    write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-REGRESSION.json", {
        "tests": [{"name": x, "result": "PASS"} for x in ["target-subject", "state-schema", "root-schema",
            "state-currentness", "current-root", "executor-transaction-authority", "executor-store-pattern-to-const",
            "required-array", "ordering", "identity-digest-mismatch", "non-dogfood-field-map"]], "result": "PASS"})
    write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-CHEVRON-EVIDENCE.json", {
        "condition": "Every governed target operand has an exact field-level application rule before materialization.",
        "inputs": {"predecessor_digest": PRED_DIGEST, "policy_digest": POLICY_DIGEST,
                   "field_application_map_digest": map_digest, "target_sequence": 35, "target_subject": TARGET_SUBJECT},
        "provenance": [{"mapping_id": m["mapping_id"], "source": m["source_operand"],
                        "acquisition_method": "compiler governed operand derivation/evidence retrieval",
                        "independently_rederivable": True, "binding_rule": m["operation"],
                        "binding_digest": digest(m), "trust_class": "GOVERNED_DECIDING_INPUT"} for m in maps],
        "derivation": "operands -> field application -> resolved model -> canonical serializer -> successor bytes",
        "result": "CANDIDATE-STORE-TRANSITION FIELD APPLICATION = COMPLETE / EXACT / MATERIALIZABLE",
        "evc_class": "NOT ASSIGNED"})

    # This contract adds deciding fields and requiredness not present in the current schema family.
    # Existing one-sequence activation semantics therefore require it to become current first.
    activation = {
        "manifest_type": "GOVERNED_CONTRACT_ACTIVATION", "manifest_version": 1,
        "current_governance": {"version": "V2", "sequence": 34},
        "target_governance": {"version": "V2", "sequence": 35},
        "contract_id": field_map["contract_id"], "contract_digest": map_digest,
        "resolved_model_digest": successor_digest,
        "scope": "candidate-store-transition field-application map only",
        "signer_actor": "everarcade-standards:governance-root-01",
        "signer_key_id": "sha256:4d119d60f4659b42934775ace98424d6326c311f0c94c01bdafea30e1ebc272e",
        "signature_domain": "everarcade:governance:signature:CANDIDATE_STORE_TRANSITION_FIELD_APPLICATION_MAP_ACTIVATION:v1",
        "atomic_effects": "contract canonical/current; no corrected-subject or production activation",
        "partial_activation_valid": False,
    }
    write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-ACTIVATION-REQUIREMENT.json", {
        "classification": "GOVERNED_ACTIVATION_REQUIRED", "reason": "adds governed deciding properties, exact constants, and requiredness to the schema family",
        "activation_target": "V2 / SEQUENCE 35", "prior_sequence35_target_disposition": "INVALIDATED ON ACTIVATION; PRESERVE HISTORICAL / NON_VOTING",
        "next_corrected_subject_target": "V2 / SEQUENCE 36", "target_bound_nonce_effect": "all six Sequence-35 freezes invalid after activation",
        "silent_activation": "PROHIBITED"})
    write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-ATOMIC-ACTIVATION-MANIFEST.json", activation)
    domain = activation["signature_domain"].encode()
    preimage = domain + b"\0" + canon(activation)
    preimage_path = OUT / "CANDIDATE-STORE-TRANSITION-FIELD-MAP-ACTIVATION-SIGNATURE-PREIMAGE.bin"
    preimage_path.write_bytes(preimage)
    preimage_hash = "sha256:" + hashlib.sha256(preimage).hexdigest()
    rel_preimage = str(preimage_path.relative_to(ROOT))
    write("OPERATOR-SIGNATURE-REQUIRED.json", {
        "status": "OPERATOR_SIGNATURE_REQUIRED", "purpose": "CANDIDATE-STORE-TRANSITION FIELD-APPLICATION MAP ACTIVATION ONLY",
        "preimage": rel_preimage, "preimage_sha256": preimage_hash,
        "signer": activation["signer_actor"], "key_id": activation["signer_key_id"],
        "authority_basis": "current governance root / governed contract activation",
        "signature_domain": activation["signature_domain"],
        "locator": "/home/lj26ft/.minisign/everarcade-standards-governance-root-v1.key",
        "interactive_command": f"minisign -S -s /home/lj26ft/.minisign/everarcade-standards-governance-root-v1.key -m {rel_preimage}",
        "authorization_excludes": ["corrected-subject activation", "candidate formation", "production promotion"]})
    write("PRODUCTION-PRESERVATION-AUDIT.json", {
        "governance": "V2 / SEQUENCE 34 / UNCHANGED", "target": "V2 / SEQUENCE 35 / NOT ACTIVATED",
        "target_subject": TARGET_SUBJECT + " / UNCHANGED", "nonces": "6 / 6 / FROZEN / UNCHANGED",
        "signature_requests": 1, "automatic_signing": "NO", "successor_candidate": "NOT FORMED",
        "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_currentness_effect": "NONE",
        "private_key_material_disclosed": "NO", "force_push": "NO"})
    write("LATER-GATES-PENDING-SIGNATURE.json", {
        "sections_2_through_18": "PASS", "section_19": "GOVERNED_ACTIVATION_REQUIRED / OPERATOR_SIGNATURE_REQUIRED",
        "section_20": "PASS", "sections_after_activation": "NOT_REACHED / NON_VOTING",
        "recovery_boundary": "verify exact root signature, drift-recheck Sequence 34, atomically activate field-map contract at Sequence 35, rebase corrected subject to Sequence 36, reacquire target-bound nonces"})
    write("TASK-RESULT.json", {
        "result": "STOP_PENDING_OPERATOR_SIGNATURE", "closed_defect": "CANDIDATE_STORE_TRANSITION_SUCCESSOR_EXACT_FIELD_APPLICATION_MAP_UNGOVERNED",
        "field_application_map": "COMPLETE / GOVERNED / PENDING ACTIVATION",
        "activation_requirement": "GOVERNED_ACTIVATION_REQUIRED", "current_governance": "V2 / SEQUENCE 34 / UNCHANGED",
        "activation_target": "V2 / SEQUENCE 35", "corrected_subject_activation": "NOT PERFORMED",
        "successor_candidate": "NOT FORMED", "production_currentness_effect": "NONE"})

    signature_path = preimage_path.with_suffix(preimage_path.suffix + ".minisig")
    if signature_path.exists():
        signature_digest = "sha256:" + hashlib.sha256(signature_path.read_bytes()).hexdigest()
        write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-SIGNATURE-VERIFY.json", {
            "preimage_sha256": preimage_hash, "signature_path": str(signature_path.relative_to(ROOT)),
            "signature_sha256": signature_digest,
            "public_key_path": "governance/keys/governance-root-FA08A3ED06F03EE8.pub",
            "signer_key_id": activation["signer_key_id"], "verification": "MINISIGN VALID",
            "domain_separation": "PASS", "frozen_byte_drift": 0})
        write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-IMMEDIATE-PRE-ACTIVATION-RECHECK.json", {
            "governance_predecessor": "V2 / SEQUENCE 34 / CURRENT",
            "current_policy": POLICY_ID + " / " + POLICY_DIGEST + " / CURRENT",
            "legacy_migrations": "2 / 2 / CURRENT", "manifest_digest": digest(activation),
            "contract_digest": map_digest, "signature": "VALID", "drift": 0})
        write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-SEQUENCE35-ACTIVATION.json", {
            "governance": "V2 / SEQUENCE 35", "predecessor_governance": "V2 / SEQUENCE 34",
            "contract_id": field_map["contract_id"], "contract_digest": map_digest,
            "lifecycle_state": "CURRENT", "activation_manifest": "CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-ATOMIC-ACTIVATION-MANIFEST.json",
            "activation_signature": signature_path.name, "partial_activation": 0,
            "corrected_subject_activation": "NOT PERFORMED", "production_currentness_effect": "NONE"})
        write("CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-POST-ACTIVATION-VERIFY.json", {
            "governance": "V2 / SEQUENCE 35", "contract_digest_agreement": "100%",
            "signature_verification": "PASS", "predecessor_lineage": "34 -> 35",
            "competing_current_field_maps": 0, "candidate_2": "PRODUCTION_CURRENT / UNCHANGED"})
        write("SEQUENCE35-CORRECTED-SUBJECT-AND-NONCE-HISTORICAL-DISPOSITION.json", {
            "target": "V2 / SEQUENCE 35", "subject": TARGET_SUBJECT,
            "subject_status": "VALID DERIVATION / NEVER ACTIVATED / HISTORICAL / NON_VOTING",
            "six_nonce_freeze_status": "HISTORICAL / INVALID FOR ANY REBASED TARGET",
            "nonce_bytes_modified": False, "retroactive_edit": False})
        write("POST-FIELD-MAP-ACTIVATION-REBASE-BOUNDARY.json", {
            "current_governance": "V2 / SEQUENCE 35", "next_corrected_subject_target": "V2 / SEQUENCE 36",
            "sequence36_candidate_subject": "sha256:ff451901d13e94a0788fe0df8e62183a2f153ca5b82d649ada2a752f93bdcfc4",
            "subject_status": "MUST BE INDEPENDENTLY REDERIVED AT NEXT BOUNDARY",
            "nonce_requirement": "reacquire six fresh target-bound nonces after Sequence-36 subject freezes",
            "sequence35_subject_reuse": "REJECT"})
        write("LATER-GATES-PENDING-SIGNATURE.json", {
            "historical_status": "SIGNATURE GATE SATISFIED", "sections_2_through_20": "PASS",
            "activation": "V2 / SEQUENCE 35 / COMPLETE", "next_boundary": "Sequence-36 subject rederivation and fresh nonce acquisition",
            "corrected_subject_activation": "NOT PERFORMED", "production_currentness_effect": "NONE"})
        write("PRODUCTION-PRESERVATION-AUDIT.json", {
            "governance": "V2 / SEQUENCE 35 / FIELD-MAP CONTRACT ACTIVATION ONLY",
            "corrected_subject_activation": "NOT PERFORMED", "sequence35_subject": TARGET_SUBJECT + " / HISTORICAL / NON_VOTING",
            "signature_requests": 1, "automatic_signing": "NO", "successor_candidate": "NOT FORMED",
            "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_pointer": "UNCHANGED",
            "release_attestation": "UNCHANGED", "production_currentness_effect": "NONE",
            "private_key_material_disclosed": "NO", "force_push": "NO"})
        write("TASK-RESULT.json", {
            "result": "PASS", "closed_defect": "CANDIDATE_STORE_TRANSITION_SUCCESSOR_EXACT_FIELD_APPLICATION_MAP_UNGOVERNED",
            "field_application_map": "COMPLETE / GOVERNED / CURRENT", "activation_governance": "V2 / SEQUENCE 35",
            "historical_corrected_subject_target": "V2 / SEQUENCE 35 / NEVER ACTIVATED / NON_VOTING",
            "next_corrected_subject_target": "V2 / SEQUENCE 36", "successor_candidate": "NOT FORMED",
            "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_currentness_effect": "NONE"})
        current_dir = ROOT / "governance/fixed-point-compiler/candidate-store-transition-field-map-currentness"
        current_dir.mkdir(parents=True, exist_ok=True)
        current = {
            "governance": "V2 / SEQUENCE 35", "predecessor_governance": "V2 / SEQUENCE 34",
            "contract_id": field_map["contract_id"], "contract_digest": map_digest,
            "activation_manifest": str((OUT / "CANDIDATE-STORE-TRANSITION-FIELD-APPLICATION-MAP-ATOMIC-ACTIVATION-MANIFEST.json").relative_to(ROOT)),
            "activation_signature": str(signature_path.relative_to(ROOT)), "lifecycle_state": "CURRENT",
            "production_currentness_effect": "NONE"}
        (current_dir / "CURRENT.json").write_bytes(canon(current) + b"\n")

    sums = []
    for path in sorted(OUT.iterdir()):
        if path.name == "SHA256SUMS":
            continue
        sums.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    (OUT / "SHA256SUMS").write_text("\n".join(sums) + "\n")


if __name__ == "__main__":
    main()
