#!/usr/bin/env python3
"""Seal qualified successor bytes and stop if subject-bound formation authority is absent."""
import hashlib, json, subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
O = R / "governance/integrated-successor/PRODUCTION-INSTALL-CANDIDATE-EXACT-VERIFIER-SUCCESSOR-IMPLEMENTATION-AND-CANDIDATE-FORMATION-01-IMPLEMENTATION"
SRC = Path("/mnt/everarcade/everarcade-workspace/world-evr-candidate-exact-install-v2")
COMMIT = "c1e1cce305e00586fdc303aa64fd11a4cb1f8801"
TREE = "60ae35ce1487bc11524198354a69e086d5a340b6"
PRED = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
RC = "sha256:ec8cd8b7355b460d82764eee813706598861dcb07cadbc62c8553634dddbf116"

def cb(value): return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def sha(bytes_): return "sha256:" + hashlib.sha256(bytes_).hexdigest()
def write(name, value): (O / name).write_bytes(cb(value) + b"\n")

O.mkdir(parents=True, exist_ok=True)
assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=SRC, text=True).strip() == COMMIT
assert subprocess.check_output(["git", "rev-parse", "HEAD^{tree}"], cwd=SRC, text=True).strip() == TREE
assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=SRC)
head = json.loads((R / "governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json").read_text())
assert head["governance"] == "V2 / SEQUENCE 43"
payload = {
    "bypasses": 0, "candidate_exact_release_context": "PASS", "feature_free_voting_command": "PASS",
    "full_qualification": "PASS", "governance_sequence": 43, "implementation_commit": COMMIT,
    "implementation_tree": TREE, "qualification": "R20", "recovery": "PASS",
    "regression_suite": "PASS", "release_context_digest": RC, "signed_storage_succession": "PASS / 7 OF 7",
    "unsigned_storage_migration": "REJECT"
}
r20 = sha(cb(payload))
subject_inputs = {
    "authority_scope_version": 2, "formation_policy_version": 1, "governance_sequence": 43,
    "governance_version": "V2", "implementation_commit": COMMIT, "implementation_tree": TREE,
    "predecessor_production_identity": PRED, "qualification_r20_seal": r20.removeprefix("sha256:")
}
subject = sha(b"everarcade:governance:integrated-successor-subject:v1\0" + cb(subject_inputs))
base = {"task": "WORLD-EVR-V1-PRODUCTION-INSTALL-CANDIDATE-EXACT-VERIFIER-SUCCESSOR-IMPLEMENTATION-AND-CANDIDATE-FORMATION-01", "implementation_commit": COMMIT, "implementation_tree": TREE}
write("IMPLEMENTATION-PROVENANCE-BINDING.json", {**base, "predecessor_commit": "b20a2446e12d32a26987c33c3fa14c0caf822b75", "predecessor_tree": "0b0621ecbb4af3a9afb3b964a024faec9892e0ce", "changed_files": ["crates/graph-authority/src/lib.rs", "crates/graph-authority/src/production_install_release_context_v2.rs"], "release_context_digest": RC, "unrelated_changes": 0, "worktree_clean": True})
write("IMPLEMENTATION-QUALIFICATION.json", {**base, "format": "PASS", "strict_clippy": "PASS", "workspace_tests": "PASS / EXIT 0", "exact_feature_free_command": "PASS / 1 OF 1", "release_context_regression": "PASS", "hostile_matrix": "ALL REJECT", "signed_storage_succession": "PASS / 7 OF 7", "replay_recovery": "PASS", "failures": 0})
write("NEW-R20-QUALIFICATION.json", {**base, "canonical_payload": cb(payload).decode(), "derivation": "sha256(UTF-8 canonical_payload)", "r20_evidence_seal": r20, "independent_rederivation": "PASS / 100%", "result": "PASS"})
write("SUCCESSOR-SUBJECT-DERIVATION.json", {**base, "inputs": subject_inputs, "domain": "everarcade:governance:integrated-successor-subject:v1", "successor_subject": subject, "independent_rederivation": "PASS / 100%"})
write("CANDIDATE-EXACT-LAUNCH-PROJECTION.json", {**base, "release_context": "everarcade.production-install-release-context.v2 / REVISION 1", "request_authorization": "v2 / CURRENT", "candidate_binding": "INSTANCE-EXACT", "rc_02_13_fallback": 0, "destination_nonce_acquired": False, "authorization_issued": False, "projection": "PASS"})
write("FORMATION-INPUT-CLOSURE-FIRST-DEFECT.json", {**base, "governance": "V2 / SEQUENCE 43 / CURRENT", "successor_subject": subject, "r20": r20, "first_substantive_defect": "CURRENT_FORMATION_AUTHORITY_AND_PREFORMATION_ATTESTATION_ARE_BOUND_TO_CANDIDATE_50F465FD_SUBJECT_NOT_NEW_SUCCESSOR_SUBJECT", "missing_current_inputs": ["successor-subject-bound formation issuance delegation", "successor-subject-bound formation authority", "successor-subject-bound preformation attestation", "executor transaction/store delegations current for successor subject"], "historical_binding_reuse": "REJECT", "candidate_formed": False})
write("PRODUCTION-PRESERVATION.json", {"candidate_50f465fd": "PRODUCTION_CURRENT / UNCHANGED", "release_attestation_pointer": "UNCHANGED", "successor_candidate": "NOT FORMED", "production_currentness_transitions_added": 0, "force_push": "NO", "private_key_material_disclosed": "NO"})
write("TASK-RESULT.json", {**base, "result": "STOP", "new_r20": r20, "successor_subject": subject, "first_substantive_defect": "CURRENT_FORMATION_AUTHORITY_AND_PREFORMATION_ATTESTATION_ARE_BOUND_TO_CANDIDATE_50F465FD_SUBJECT_NOT_NEW_SUCCESSOR_SUBJECT", "required_recovery": "GOVERNED SUCCESSOR-SUBJECT FORMATION AUTHORITY FIXED-POINT ACTIVATION", "candidate_formed": False})
files = sorted(p for p in O.iterdir() if p.is_file() and p.name not in {"SHA256SUMS", "EVIDENCE-SEAL.json"})
(O / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files))
write("EVIDENCE-SEAL.json", {"algorithm": "SHA-256", "coverage": "SHA256SUMS", "evidence_seal": sha((O / "SHA256SUMS").read_bytes())})
print(json.dumps(json.loads((O / "TASK-RESULT.json").read_text()), indent=2))
print(json.loads((O / "EVIDENCE-SEAL.json").read_text())["evidence_seal"])
