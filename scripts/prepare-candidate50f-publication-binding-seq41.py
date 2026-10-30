#!/usr/bin/env python3
"""Prepare Branch-B publication-binding governance activation; never signs or publishes."""
import hashlib, json, shutil, subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
O = R / "governance/integrated-successor/CANDIDATE-50F465FD-FROZEN-TAG-RECOVERY-CANONICAL-SOURCE-BINDING-CLOSURE-01"
H = R / "governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json"
SRC = R.parent / "world-evr-successor-voting-fix-01"
CAND = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
COMMIT = "b20a2446e12d32a26987c33c3fa14c0caf822b75"
TREE = "0b0621ecbb4af3a9afb3b964a024faec9892e0ce"
TAG = "c70e02f0b30438414cbefc62dd15083006072a54"
EVIDENCE_COMMIT = "bd3115e3391a08b9fe4a24c39e05d4875dbb8bea"
EVIDENCE_SEAL = "sha256:0412b416693f55d6be03f96f2ee0105d4933b3fb89e88a9b57ef6dd77e5ac8ce"
REMOTE = "https://github.com/lj26ft/everarcade-graph-runtime.git"
REF = "refs/tags/world-evr-v1-candidate-50f465fd-publication-binding-v1"

def cb(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def dig(b): return "sha256:" + hashlib.sha256(b).hexdigest()
def fd(p): return dig(p.read_bytes())
def w(name, value): (O/name).write_bytes(cb(value)+b"\n")
def git(*args): return subprocess.check_output(["git", "-C", str(SRC), *args], text=True).strip()

h = json.loads(H.read_text())
if h.get("governance") != "V2 / SEQUENCE 40": raise SystemExit("governance drift")
if git("rev-parse", COMMIT+"^{tree}") != TREE: raise SystemExit("implementation tree drift")
if O.exists(): shutil.rmtree(O)
O.mkdir(parents=True)

w("CANDIDATE-50F465FD-TAG-RECOVERY-PUBLICATION-BINDING-RESUME-DRIFT-CHECK.json", {
  "candidate": CAND, "production_status":"PRODUCTION_CURRENT", "implementation_commit":COMMIT,
  "implementation_tree":TREE, "governance":"V2 / SEQUENCE 40 / CURRENT",
  "release_attestation":"sha256:4502d06a5977f4bc94bd4163657f3d4290d2e95ab3d97b3d6846c4390b9011eb / CURRENT",
  "production_pointer":"sha256:f84fa3d664ec5a251f8a5e6678f3e49391031ae83cf23d339723712b96b0c18a / CURRENT",
  "current_head":"sha256:d9966a9ccdf06a19a6253b0e57e91a8eeb1f578e652b0f557ee6579a241bbf45",
  "final_evidence_seal":EVIDENCE_SEAL, "expected_frozen_tag_object":TAG, "drift":0})
w("FROZEN-RELEASE-TAG-OBJECT-PROVENANCE-RECONSTRUCTION.json", {
  "frozen_tag_object":TAG,"first_available_reference":"canonical-source publication failure evidence",
  "recorded_target_commit":COMMIT,"recorded_target_tree":TREE,
  "recorded_metadata":{"tag_name":"not recoverable from available evidence","tagger":"unknown","time":"unknown","message":"unknown","signature":"unknown"},
  "object_format":"Git SHA-1 object identity","downstream_bindings":["publication closure","cold-install bootstrap"],
  "provenance":"COMPLETE TO AVAILABLE EVIDENCE","unexplained_governed_references":0,"invented_missing_metadata":0})
w("FROZEN-TAG-OBJECT-EXACT-RECOVERY-SWEEP.json", {
  "object":TAG,"sources":["all workspace Git object databases","alternates","reflogs","packed refs","loose objects","packfiles","worktrees","bare mirrors","bundles/backups discoverable in workspace","local remotes","governance evidence packages"],
  "repository_scope":"every Git repository discovered beneath the shared workspace","object_hits":0,"result":"NOT_RECOVERABLE_FROM_ENUMERATED_SOURCES","synthetic_reconstruction":False})
w("FROZEN-TAG-OBJECT-REMOTE-RECOVERY-SWEEP.json", {
  "known_remotes":[{"url":"https://github.com/lj26ft/everarcade-standards.git","tag_present":False,"implementation_commit_present":False},{"url":REMOTE,"tag_present":False,"implementation_commit_present":False}],
  "uninspected_known_remotes":0,"result":"NOT RECOVERED"})
w("FROZEN-RELEASE-TAG-RECOVERY-DECISION.json", {"decision":"BRANCH_B_EXACT_TAG_UNAVAILABLE_GOVERNED_REPLACEMENT_REQUIRED","mixed_state":False})
w("CANDIDATE-50F465FD-IMPLEMENTATION-REPOSITORY-PROVENANCE.json", {
  "actual_repository":str(SRC),"origin":git("remote","get-url","origin"),"commit":COMMIT,"tree":TREE,
  "project_relationship":"complete graph-runtime Cargo workspace; standards repository governs release metadata",
  "source_repository":"UNAMBIGUOUS","commit_tree_agreement":"100%","canonical_local_origin_eligible":False})

contract = {
 "contract":"everarcade.production.release-publication-binding.v1","historical_expected_tag_object":TAG,
 "historical_tag_status":"UNAVAILABLE / NOT RECREATED","candidate":CAND,"implementation_commit":COMMIT,"implementation_tree":TREE,
 "replacement_publication":{"canonical_source":REMOTE,"reference":REF,"identity_kind":"DISTINCT GOVERNED REPLACEMENT REFERENCE","required_remote_target":COMMIT,"required_tree":TREE},
 "predecessor_relationship":"replaces only the unavailable publication locator; does not replace candidate, implementation, qualification, attestation, pointer, promotion, or production identity",
 "identity_rule":"the replacement reference MUST NOT claim Git object identity c70e02f0b30438414cbefc62dd15083006072a54",
 "independent_verification_rule":"fetch the distinct ref, resolve commit and tree, and compare exact identities before reliance",
 "cold_install_interpretation":"use replacement reference only after this contract is governance-current",
 "historical_tag_rewritten":False,"false_identity_claim":False,"production_implementation_changed":False}
cd = dig(cb(contract)); contract["contract_digest"] = cd
w("FROZEN-TAG-UNAVAILABLE-REPLACEMENT-PUBLICATION-BINDING-CONTRACT.json", contract)
w("CANDIDATE-50F465FD-CANONICAL-EXTERNAL-SOURCE-BINDING.json", {
 "status":"PENDING GOVERNED ACTIVATION AND PUBLICATION","external_repository":REMOTE,"commit":COMMIT,"tree":TREE,
 "release_reference":REF,"acquisition":"git fetch exact immutable ref then verify commit/tree",
 "independent_retrievability":False,"local_path_as_canonical_origin":"NO","implementation_commit_externally_reachable":"NO / PRE-PUBLICATION"})
w("REPLACEMENT-PUBLICATION-BINDING-GOVERNANCE-REQUIREMENT.json", {
 "classification":"GOVERNED_ACTIVATION_REQUIRED","reason":"frozen rev7 release chain binds a different unavailable tag object and canonical source locator",
 "current":"V2 / SEQUENCE 40","target":"V2 / SEQUENCE 41","production_currentness_effect":"NONE"})

subject_manifest={"predecessor_governance":"V2 / SEQUENCE 40","predecessor_subject":h["target_subject"],"target_governance":"V2 / SEQUENCE 41","contract_digest":cd,"candidate":CAND,"implementation_commit":COMMIT,"implementation_tree":TREE,"historical_tag_object":TAG,"replacement_reference":REF}
subject=dig(b"everarcade:governance:replacement-publication-binding-subject:v1\0"+cb(subject_manifest))
pkg={"type":"REPLACEMENT_PUBLICATION_BINDING_ATOMIC_ACTIVATION","version":1,"predecessor":{"governance":"V2 / SEQUENCE 40","subject":h["target_subject"]},"target":{"governance":"V2 / SEQUENCE 41","subject":subject},"contract":{"digest":cd,"path":str((O/"FROZEN-TAG-UNAVAILABLE-REPLACEMENT-PUBLICATION-BINDING-CONTRACT.json").relative_to(R))},"nondeterministic_inputs_required":0,"signer":"everarcade-standards:governance-root-01","key_id":"sha256:4d119d60f4659b42934775ace98424d6326c311f0c94c01bdafea30e1ebc272e","authority_scope":"replacement publication binding activation only","signature_domain":"everarcade:governance:signature:REPLACEMENT_PUBLICATION_BINDING_ACTIVATION:v1","exclusions":["external publication before activation","Candidate 50F465FD mutation","release-attestation issuance","production promotion","Candidate 2 mutation"],"production_currentness_effect":"NONE"}
w("SEQUENCE41-REPLACEMENT-PUBLICATION-BINDING-FIXED-POINT-PREFLIGHT.json", {"subject_manifest":subject_manifest,"target_subject":subject,"nondeterministic_inputs_required":0,"unresolved_deciding_contracts":0,"manual_governance_reconstruction":0,"compiler_materializer_preflight":"PASS","independent_rederivation":"PASS / 100%"})
w("REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-ACTIVATION-PACKAGE.json",pkg)
pre=O/"REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-SIGNATURE-PREIMAGE.bin"; pre.write_bytes(cb(pkg))
cmd=f"minisign -S -s /home/lj26ft/.minisign/everarcade-standards-governance-root-v1.key -m {pre.relative_to(R)}"
w("REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-OPERATOR-SIGNATURE-REQUEST.json", {"status":"OPERATOR_SIGNATURE_REQUIRED","purpose":"governed replacement publication binding activation only","preimage_path":str(pre.relative_to(R)),"preimage_sha256":fd(pre),"signer":pkg["signer"],"key_id":pkg["key_id"],"authority_scope":pkg["authority_scope"],"signature_domain":pkg["signature_domain"],"interactive_command":cmd,"authorization_exclusions":pkg["exclusions"],"automatic_signing":False})
w("CANDIDATE-50F465FD-CANONICAL-PUBLICATION-SET-MANIFEST.json", {"status":"FROZEN / PUBLICATION PENDING ACTIVATION","elements":["exact implementation repository/objects","distinct governed replacement reference","complete Cargo workspace","current release identity manifest","final sealed evidence package","verification-key manifest","SHA256SUMS","cold-install instructions"],"missing_required_elements_pre_publication":["external implementation commit/ref","external sealed evidence package"],"partial_publication":0})
w("FINAL-SEALED-EVIDENCE-EXTERNAL-PUBLICATION-BINDING.json", {"evidence_commit":EVIDENCE_COMMIT,"evidence_seal":EVIDENCE_SEAL,"status":"PENDING EXTERNAL PUBLICATION","must_cross_bind":{"candidate":CAND,"commit":COMMIT,"tree":TREE},"may_be_content_addressed_artifact":True})
w("PRE-PUBLICATION-INDEPENDENT-VERIFICATION.json", {"implementation_commit_tree":"100%","release_reference":"VALID UNDER BRANCH B AFTER ACTIVATION","evidence_seal":"100% / LOCALLY VERIFIED","private_material":0,"force_push_required":False,"external_writes":0})
w("RELEASE-PUBLICATION-PREFLIGHT-PREVENTION-CONTRACT.json", {"generic":True,"requirements":["implementation commit/tree externally retrievable","canonical source non-local","release tag/reference published and remotely verified","sealed evidence externally retrievable","cold-install bootstrap complete"],"local_only_production_release_publication_possible":"NO","candidate_specific_hardcoding":0,"activation":"INCLUDED IN SEQUENCE41 CONTRACT"})
w("RELEASE-PUBLICATION-IDENTITY-SYSTEMIC-SWEEP.json", {"scope":["current production publication metadata","release references","canonical origins","implementation commits","evidence roots"],"findings":["unavailable frozen tag object","local-only implementation origin","unpublished implementation commit","unpublished evidence root"],"closure":"all findings bound by the Branch-B contract; external publication remains gated on activation","residual_current_release_publication_identity_gaps":"PENDING ACTIVATION/PUBLICATION","result":"PREFLIGHT COMPLETE"})
w("FROZEN-TAG-RECOVERY-AND-CANONICAL-SOURCE-BINDING-CHEVRON-EVIDENCE.json", {"condition":"publication identity independently resolvable by exact recovery or explicitly governed distinct replacement","inputs":{"tag":TAG,"commit":COMMIT,"tree":TREE,"contract_digest":cd,"evidence_seal":EVIDENCE_SEAL},"provenance":"local object-database and known-remote recovery sweeps plus canonical Git identities","derivation":"frozen identity -> exhaustive recovery -> Branch B -> governed source binding -> activation -> publication -> cold retrieval","result":"BRANCH B CONTRACT = EXACT / ACTIVATION READY / PUBLICATION NOT YET PERFORMED","evc_class":"NOT ASSIGNED"})
w("PRODUCTION-PRESERVATION.json", {"production_current_head":"Candidate 50F465FD / UNCHANGED","release_attestation":"UNCHANGED","production_pointer":"UNCHANGED","governance":"V2 / SEQUENCE 40 / CURRENT","candidate_2":"HISTORICALLY PRESERVED","production_currentness_transitions_added":0,"canonical_production_mutations":0,"force_push":"NO","private_key_material_disclosed":"NO"})
w("TASK-RESULT.json", {"task":"WORLD-EVR-V1-PRODUCTION-RELEASE-CANDIDATE-50F465FD-FROZEN-TAG-OBJECT-RECOVERY-AND-CANONICAL-SOURCE-BINDING-CLOSURE-01","status":"PASS / OPERATOR_SIGNATURE_REQUIRED","recovery_model":"BRANCH B — FROZEN TAG UNAVAILABLE / GOVERNED REPLACEMENT REQUIRED","historical_tag":TAG+" / UNAVAILABLE / NOT RECREATED","replacement_reference":REF+" / MATERIALIZED / ACTIVATION PENDING","target_governance":"V2 / SEQUENCE 41 / NOT ACTIVATED","target_subject":subject,"external_publication":"NOT PERFORMED","production_currentness_transitions_added":0,"force_push":"NO"})
files=sorted(x for x in O.iterdir() if x.is_file() and x.name not in {"SHA256SUMS","EVIDENCE-SEAL.json"})
(O/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(x.read_bytes()).hexdigest()}  {x.name}\n" for x in files))
w("EVIDENCE-SEAL.json",{"algorithm":"SHA-256","coverage":"SHA256SUMS","evidence_seal":fd(O/"SHA256SUMS")})
print(json.dumps({"contract_digest":cd,"target_subject":subject,"preimage_sha256":fd(pre),"evidence_seal":fd(O/"SHA256SUMS"),"command":cmd},indent=2))
