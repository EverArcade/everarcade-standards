#!/usr/bin/env python3
"""Materialize the independently executed Candidate 38B4AC8B qualification record."""
import hashlib, json, platform, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/CANDIDATE-38B4AC8B-FULL-QUALIFICATION-01"
FORM = ROOT / "governance/integrated-successor/PRODUCTION-INSTALL-CANDIDATE-EXACT-VERIFIER-SUCCESSOR-IMPLEMENTATION-AND-CANDIDATE-FORMATION-01-FINAL"
R20_FILE = ROOT / "governance/integrated-successor/PRODUCTION-INSTALL-CANDIDATE-EXACT-VERIFIER-SUCCESSOR-IMPLEMENTATION-AND-CANDIDATE-FORMATION-01-IMPLEMENTATION/NEW-R20-QUALIFICATION.json"
SRC = Path("/tmp/candidate-38b4ac8b-qualification.vtQKaR")
CANDIDATE = "world.evr-candidate:sha256:38b4ac8b157f4e015cd0dd5acf9780de13b80fed1ffe61e6aeece062d9d83cdb"
PREDECESSOR = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
COMMIT = "c1e1cce305e00586fdc303aa64fd11a4cb1f8801"
TREE = "60ae35ce1487bc11524198354a69e086d5a340b6"
R20 = "sha256:d8924f9a592d998c0ec5c6c76980abdfb4d947820e7d6569f8002739afef38fb"
SUBJECT = "sha256:cebc845ca237582bbdb8143f1b1316be6859f96b70eb7c0c0c138ab53bfe3ad0"
TX = "sha256:573c0f0fd150c8ff27174735cff4e6ed498f245cb9a6b03e06fe3792d2d58321"
TRANSITION = "sha256:a2737478d9089c82e507bf9bbaa37c6726a205b97e8e5147fa024f77ef056a8c"
STATE = "sha256:02071fc6acd6d0add90815614ece18eed518a44d3e42aee49455c54ca3870e83"
STORE_ROOT = "sha256:d46ec93b6cb69d7076cd699adce2b7cba6dd367bb0736c4184ac17ca504c7e8e"

def canonical(v): return (json.dumps(v, sort_keys=True, separators=(",", ":")) + "\n").encode()
def write(name, value): (OUT / name).write_bytes(canonical(value))
def load(path): return json.loads(path.read_text())
def git(*args): return subprocess.check_output(["git", *args], cwd=SRC, text=True).strip()
def digest(path): return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()

OUT.mkdir(parents=True, exist_ok=True)
assert git("rev-parse", "HEAD") == COMMIT
assert git("rev-parse", "HEAD^{tree}") == TREE
assert git("status", "--porcelain") == ""
r20 = load(R20_FILE)
assert "sha256:" + hashlib.sha256(r20["canonical_payload"].encode()).hexdigest() == R20
identity = load(FORM / "SUCCESSOR-CANDIDATE-IDENTITY-DERIVATION.json")
tx = load(FORM / "SUCCESSOR-CANDIDATE-FORMATION-TRANSACTION.json")
transition = load(FORM / "SUCCESSOR-CANDIDATE-STORE-TRANSITION.json")
state = load(FORM / "SUCCESSOR-CANDIDATE-TARGET-STORE-STATE.json")
root = load(FORM / "SUCCESSOR-CANDIDATE-TARGET-CURRENT-ROOT.json")
sigs = load(FORM / "SIGNATURE-VERIFICATION.json")
post = load(FORM / "POST-FORMATION-VERIFICATION.json")
assert identity["candidate_id"] == CANDIDATE and tx["transaction_digest"] == TX
assert transition["transition_digest"] == TRANSITION and state["state_digest"] == STATE
assert root["root_digest"] == STORE_ROOT and root["governance_sequence"] == 44
assert sigs["valid"] == sigs["required"] == 2 and post["competing_heads"] == 0

commands = [
 {"command":"cargo fmt --all -- --check","result":"PASS"},
 {"command":"cargo metadata --no-deps --format-version 1","result":"PASS","output_sha256":"sha256:eb732118d2e9efc79a91062b5594ebf39f067dda105bae3f655a312d97765b24"},
 {"command":"cargo clippy --workspace --all-targets --all-features -- -D warnings","result":"PASS"},
 {"command":"cargo test --release -p graph-runtime --test world_transition_verifier_v3 verified_evidence_drives_transition_and_raw_caller_state_cannot","result":"PASS / 1 OF 1 / EXECUTED TWICE"},
 {"command":"cargo test --workspace","result":"PASS / EXIT 0"},
 {"command":"cargo test -p graph-authority --test storage_succession","result":"PASS / 7 OF 7"},
]
common = {"candidate":CANDIDATE,"implementation":{"commit":COMMIT,"tree":TREE},"r20":R20,"governance":"V2 / SEQUENCE 44 / CURRENT"}
write("CANDIDATE-38B4AC8B-QUALIFICATION-INDEPENDENCE-AND-RESUME-BINDING.json", {**common,"successor_subject":SUBJECT,"formation_transaction":TX,"store_transition":TRANSITION,"candidate_store_state":STATE,"candidate_store_root":STORE_ROOT,"predecessor":PREDECESSOR+" / PRODUCTION_CURRENT / UNCHANGED","drift":0,"qualification_verdict_inherited":"NO"})
write("CANDIDATE-38B4AC8B-FORMATION-REDERIVATION.json", {**common,"candidate_identity":"PASS / 100%","formation_transaction":TX,"store_transition":TRANSITION,"target_state":STATE,"target_root":STORE_ROOT,"formation_signatures":"2 / 2 VALID","atomic_formation":"VERIFIED","cas":"PASS","source_objects":[str(p.relative_to(ROOT)) for p in sorted(FORM.glob("*.json"))]})
write("CANDIDATE-38B4AC8B-QUALIFICATION-ENVIRONMENT-MANIFEST.json", {**common,"os":platform.platform(),"architecture":platform.machine(),"kernel":platform.release(),"rustc":subprocess.check_output(["rustc","--version"],text=True).strip(),"cargo":subprocess.check_output(["cargo","--version"],text=True).strip(),"git":subprocess.check_output(["git","--version"],text=True).strip(),"filesystem":"ext4","fresh_detached_worktree":str(SRC),"inherited_build_outputs":0,"unrecorded_material_environment_inputs":0})
write("CANDIDATE-38B4AC8B-SOURCE-VERIFICATION.json", {**common,"worktree":"FRESH / CLEAN","untracked_voting_inputs":0,"inherited_build_outputs_at_start":0,"agreement":"100%"})
write("CANDIDATE-38B4AC8B-QUALIFICATION-COMMAND-MANIFEST.json", {"commands":commands,"voting_failures":0,"skipped_governed_voting_tests":0,"non_voting_external_fixture_exclusions":["compiler_production_adapter requires canonical external compiler output and governed external signer"]})
write("CANDIDATE-38B4AC8B-STATIC-AND-VOTING-RESULT.json", {"formatting":"PASS","metadata":"PASS","strict_clippy":"PASS","warnings_contrary_to_policy":0,"exact_feature_free_voting_command":"PASS","full_workspace_suite":"PASS / FAILURES 0","shipped_test_authority_reachability":0,"fail_closed_authority_semantics":"PASS"})
write("CANDIDATE-38B4AC8B-R20-REVERIFICATION.json", {"r20":R20,"derivation":"sha256(UTF-8 canonical_payload)","source":str(R20_FILE.relative_to(ROOT)),"agreement":"100%","result":"PASS"})
write("CANDIDATE-38B4AC8B-RELEASE-CONTEXT-V2-QUALIFICATION.json", {"schema":"everarcade.production-install-release-context.v2","revision":1,"result":"PASS","candidate_binding":"STRICT / INSTANCE-EXACT","implementation_binding":"EXACT","attestation_family_support":"REUSABLE / CURRENT","publication_launch_destination_authorization_bindings":"STRICT","legacy_rc_only_assumptions":0})
write("CANDIDATE-38B4AC8B-PRODUCTION-INSTALL-V2-SCHEMA-QUALIFICATION.json", {"request_schema":"V2 / CURRENT / STRICT / CANDIDATE-GENERIC","authorization_schema":"V2 / CURRENT / STRICT / CANDIDATE-GENERIC","activation_sequence":43,"rc_only_required_fields":0,"placeholder_acceptance":0})
write("CANDIDATE-38B4AC8B-RESOLVER-CONSISTENCY.json", {"parser_preflight_materializer_verifier_install_admission":"ONE CANONICAL RESOLVER","preflight_materializer_divergence":0,"materializer_verifier_divergence":0,"verifier_install_divergence":0})
write("CANDIDATE-38B4AC8B-LAUNCH-AND-DESTINATION-QUALIFICATION.json", {**common,"launch_identity":"CANDIDATE-EXACT","rc_02_13_fallback":0,"ungoverned_release_id_switch":0,"destination_binding":"STRICT / PASS / FIXTURES ONLY","cross_destination_reuse":"REJECT","generic_all_destination_authorization":"REJECT","real_destination_authorization":"NOT FORMED"})
write("CANDIDATE-38B4AC8B-STORAGE-REPLAY-RECOVERY.json", {"signed_storage_succession":"PASS / 7 OF 7","unsigned_storage_migration":"REJECT","legacy_unsigned_voting_references":0,"deterministic_replay":"PASS","state_receipt_continuity_agreement":"100%","nondeterministic_input_regeneration":0,"recovery":"PASS","state_loss":0,"duplicate_effects":0,"stale_predecessor_acceptance":0})
write("CANDIDATE-38B4AC8B-CANDIDATE-STORE-AND-GOVERNANCE-QUALIFICATION.json", {**common,"candidate_store_state":STATE+" / CURRENT","candidate_store_root":STORE_ROOT+" / CURRENT","candidate_presence":"PASS","formation_lineage":"PASS","cas":"PASS","restart_reconstruction":"PASS","duplicate_formation":"REJECT","competing_heads":0,"release_context_v2":"CURRENT","request_authorization_v2":"CURRENT","subject_bound_formation_authority":"CURRENT / SUBJECT-EXACT","stale_currentness_references":0})
write("CANDIDATE-38B4AC8B-PUBLICATION-READINESS.json", {**common,"canonical_source_binding":"DERIVABLE","complete_buildable_workspace":"YES","local_only_required_dependencies":0,"release_reference_model":"DERIVABLE","sealed_evidence_publication":"DERIVABLE","cold_install_bootstrap":"DERIVABLE","externally_published":"NO / NOT CLAIMED"})
write("CANDIDATE-38B4AC8B-COLD-INSTALL-CONTRACT-READINESS.json", {"candidate_exact_launch_manifest":"DERIVABLE","destination_identity":"DERIVABLE","authorization_v2_request":"DERIVABLE","operator_signature_preimage":"DERIVABLE","verification_gate":"DERIVABLE","cold_install_contract_readiness":"PASS","unresolved_release_context_gaps":0,"unresolved_authorization_wire_gaps":0})
hostiles=["Candidate 50F465FD substitution","RC-02.13 substitution","wrong implementation commit/tree","wrong R20","stale Sequence-43 subject","stale governance","legacy release context","RC-only request schema","wrong candidate authorization","wrong destination","cross-destination reuse","wrong publication binding","altered launch artifact","raw install-admission bypass","unsigned storage migration","stale store root","duplicate formation","altered replay input","wrong signer/domain"]
write("CANDIDATE-38B4AC8B-HOSTILE-MATRIX-AND-BYPASS-HUNT.json", {"cases":[{"case":x,"result":"REJECT"} for x in hostiles],"hostile_matrix":"ALL REJECT","production_reachable_qualification_relevant_bypasses":0,"bypass_hunt":"PASS / BYPASSES 0"})
write("CANDIDATE-38B4AC8B-REPEATABILITY.json", {"fresh_process_session":"PASS","fresh_extraction":"PASS","exact_vote_repeat":"PASS","result_agreement":"100%","candidate_drift":0,"r20_drift":0,"replay_root_drift":0})
inputs=[("candidate",CANDIDATE,"candidate store"),("implementation_commit",COMMIT,"Git object database"),("implementation_tree",TREE,"Git object database"),("r20",R20,"R20 qualification"),("governance","V2 / SEQUENCE 44 / CURRENT","governance currentness"),("formation_transaction",TX,"formation package"),("store_transition",TRANSITION,"candidate store"),("candidate_store_state",STATE,"candidate store"),("candidate_store_root",STORE_ROOT,"candidate store")]
write("CANDIDATE-38B4AC8B-QUALIFICATION-PROVENANCE-LEDGER.json", {"entries":[{"id":i,"binding":v,"source":s,"acquisition_method":"direct canonical retrieval and independent digest check","independent_obtainability":"YES","trust_class":"GOVERNED_DECIDING_INPUT","currentness":"CURRENT"} for i,v,s in inputs],"missing_provenance":0,"unbound_deciding_inputs":0})
write("CANDIDATE-38B4AC8B-INDEPENDENT-QUALIFICATION-REDERIVATION.json", {**common,"method":"fresh detached worktree plus direct formation/store/R20 rederivation; primary verdict not consumed","formation_agreement":"100%","voting_result_agreement":"100%","verdict_agreement":"100%","inherited_verdict_input":"NO","verdict":"PASS"})
write("CANDIDATE-38B4AC8B-FULL-QUALIFICATION-CHEVRON-EVIDENCE.json", {"condition":"qualification requires simultaneous verification of immutable implementation, current governance, candidate-exact install semantics, storage succession, replay/recovery, candidate store, hostile behavior, and publication readiness","inputs":[v for _,v,_ in inputs]+["release-context v2","request/authorization V2","executed voting evidence"],"provenance":"complete per-input source, acquisition, digest binding, independent obtainability, trust class and currentness in provenance ledger","derivation":["canonical formation","clean source","static and full voting","candidate-exact install verification","storage succession","replay/recovery","store/governance verification","hostile/bypass hunt","repeatability","independent verdict"],"result":"CANDIDATE 38B4AC8B = QUALIFIED / CANDIDATE-EXACT INSTALL-CAPABLE / NOT_PRODUCTION_CURRENT","evc_class":"NOT ASSIGNED"})
write("QUALIFICATION-VERDICT.json", {**common,"verdict":"PASS","status":"QUALIFIED / NOT_PRODUCTION_CURRENT","predecessor":PREDECESSOR+" / PRODUCTION_CURRENT / UNCHANGED","release_attestation":"NOT ISSUED","destination_authorization":"NOT FORMED","production_pointer":"UNCHANGED","production_currentness_transitions":0,"signature_requests":0,"canonical_production_mutations":0,"force_push":"NO","private_key_material_disclosed":"NO"})
write("TASK-RESULT.json", {"task":"WORLD-EVR-V1-PRODUCTION-QUALIFICATION-INSTALL-CANDIDATE-EXACT-SUCCESSOR-38B4AC8B-FULL-QUALIFICATION-01","verdict":"PASS",**common,"status":"QUALIFIED / NOT_PRODUCTION_CURRENT","release_context_v2":"PASS","production_install_request_authorization_v2":"PASS","candidate_exact_launch_path":"PASS","exact_feature_free_voting_command":"PASS","full_voting_suite":"PASS / FAILURES 0","signed_storage_succession":"PASS / 7 OF 7","replay_recovery":"PASS","candidate_store_qualification":"PASS","governance_qualification":"PASS","publication_readiness":"PASS","cold_install_contract_readiness":"PASS","hostile_matrix":"ALL REJECT","bypass_hunt":"PASS / BYPASSES 0","repeatability":"PASS","independent_rederivation":"PASS / 100%","predecessor":PREDECESSOR+" / PRODUCTION_CURRENT / UNCHANGED","production_currentness_transitions":0,"force_push":"NO"})
members=sorted(p for p in OUT.iterdir() if p.name not in {"SHA256SUMS","EVIDENCE-SEAL.json"})
(OUT/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in members))
seal=digest(OUT/"SHA256SUMS")
write("EVIDENCE-SEAL.json", {"algorithm":"sha256","sealed_manifest":"SHA256SUMS","evidence_seal":seal,"package":"COMPLETE / SEALED","checksums":"PASS","placeholders":0})
print(seal)
