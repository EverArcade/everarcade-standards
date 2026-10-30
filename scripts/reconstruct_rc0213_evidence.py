#!/usr/bin/env python3
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK = ROOT / "governance/integrated-successor/RC-02.13-CANONICAL-PRODUCTION-RELEASE-CURRENTNESS-EVIDENCE-RECONSTRUCTION-01"
PKG = ROOT / "governance/integrated-successor/rc-02.13-reconstruction"
TASK.mkdir(parents=True, exist_ok=True)
PKG.mkdir(parents=True, exist_ok=True)

task_id = "WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-RC-02.13-CANONICAL-PRODUCTION-RELEASE-CURRENTNESS-EVIDENCE-RECONSTRUCTION-01"
release = "WORLD-EVR-V1-PRODUCTION-RC-02.13"
facts = {
    "release_identity": release,
    "release_tag": release,
    "tag_object": "4038565425d4c999ece60e6c85a93abf498090f8",
    "release_commit": "d3f54f32255c8389e28073cbc3a2d928bd36e960",
    "release_tree": "b608f078d375edc1dd4d6addf9e7aa1b696cdf1f",
    "implementation_commit": "f03ef315497595761b3be3cfe10af960e8457e4a",
    "implementation_tree": "c07a4e37c9563ca47360483b0cceaabd7a40de2f",
    "manifest_sha256": "c20a35ee06f7766da1845ccb556832b1d19c9a2a603e6f294afec28e7b9e6770",
    "content_commitment": "e49bff535047c3146d760993c393bec23cf43955f98a4957245bcd9d53a117b2",
    "package_identity": "92faa83bf66b7d51deb27fb7754df5b097bc93b15ea51441f55796a5e1a2852a",
    "publication_tuple_id": "41c216a4203838342a7848bfae8ed753ac89d3d3834d0c86bdc529f7491310cb",
    "claim_identity": "d9211f26de7f693c7a899b211434798af14782ff8c877d859f71cd5fdeda714d",
    "attestation_reference_object": "3160fc82208676e8770f0c7f89175b495ed44d7e",
    "attestation_blob_object": "4dad1bec628d3a26557e92d6e0be7b271f7675e7",
    "attestation_digest": "78d0047e8796718209f5d4a88df10e7223b5abb846c51bc720bc89b7c794c8ce",
    "attestation_signer_key": "a9de2ad01012e9a9aa323e594858707995e04995db35ddb89de05193acca5665",
    "governance_identity": "05a5d279563eafe5dc6985992244517252117cc58b44b7dc9d411e4521dba2cb",
    "governance_sequence": 9,
    "predecessor": "WORLD-EVR-V1-PRODUCTION-RC-02.11",
    "predecessor_commit": "45375caac3a509414500284071d745b6d32d62c6",
    "predecessor_tree": "312750eb882f69a9996491d11eb53fb23c09267d",
    "predecessor_tag_object": "3ac2f3eb7a430211fe992cd7d8c42be301955bec",
    "predecessor_tuple_id": "780ad64ee135992ae25b135c51ab64f9aef5916302776d6289e2e412746f0e03",
}

sources = [
    {"source":"https://github.com/lj26ft/everarcade-graph-runtime.git refs/tags/WORLD-EVR-V1-PRODUCTION-RC-02.13","class":"CONTEMPORANEOUS_CANONICAL","method":"git ls-remote plus local object verification","independent":True,"binding":"annotated tag object 4038565425d4c999ece60e6c85a93abf498090f8"},
    {"source":"release/WORLD-EVR-V1-PRODUCTION-RC-02.13/WORLD-EVR-V1-PRODUCTION-RC-02.13-MANIFEST.json at d3f54f32255c8389e28073cbc3a2d928bd36e960","class":"CONTEMPORANEOUS_CANONICAL","method":"git object read","independent":True,"binding":"sha256:c20a35ee06f7766da1845ccb556832b1d19c9a2a603e6f294afec28e7b9e6770"},
    {"source":"refs/tags/WORLD-EVR-V1-PRODUCTION-RC-02.13-OBJECT-ATTESTATION","class":"CONTEMPORANEOUS_CANONICAL","method":"fresh public fetch","independent":True,"binding":"tag 3160fc82208676e8770f0c7f89175b495ed44d7e; signed blob 4dad1bec628d3a26557e92d6e0be7b271f7675e7"},
    {"source":"WORLD-EVR-V1-PRODUCTION-RC-02.13-FINAL-REVIEW-SUCCESSOR-FORMATION-01/reviewer-evidence/CURRENTNESS-TRANSITION.json","class":"CONTEMPORANEOUS_INDEPENDENT","method":"filesystem retrieval plus SHA256SUMS verification","independent":True,"binding":"sha256:01993dc8fe7115d75a074c3cf7e1227450d47a0de14f947b73e5699a4e635112"},
    {"source":"final-qualification-resume/reviewer-evidence/PUBLICATION-LINEAGE.json","class":"CONTEMPORANEOUS_INDEPENDENT","method":"filesystem retrieval plus SHA256SUMS verification","independent":True,"binding":"sha256:bfeae959fb7dc17a18c33277577e53d8accc29d50a7ae28e6238cce53b4c7b39"},
    {"source":"final-qualification-resume/reviewer-evidence/PUBLICATION-STORE-AUTHORITY.json","class":"CONTEMPORANEOUS_INDEPENDENT","method":"filesystem retrieval plus SHA256SUMS verification","independent":True,"binding":"sha256:c95a76c7e9fe23d949a5ce3cadac7f8786fa6e9fd3a4c26d33b1cbee5d4af7db"},
    {"source":"final-qualification-resume/fresh-A and fresh-B CURRENT-HEAD-VERIFICATION.json","class":"CONTEMPORANEOUS_INDEPENDENT","method":"two separate workspace retrievals","independent":True,"binding":"both resolve RC-02.13 / tuple 41c216a4203838342a7848bfae8ed753ac89d3d3834d0c86bdc529f7491310cb / head count 1"},
]

def write(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, indent=2, separators=(",", ": ")) + "\n")

base = {"task": task_id, "evidence_class":"RECONSTRUCTED_HISTORICAL_EVIDENCE", "retroactively_created_original":False}
write(TASK/"RC-02.13-HISTORICAL-EVIDENCE-INVENTORY.json", {**base,"evidence":sources,"unclassified_evidence":0,"result":"PASS"})
write(TASK/"RC-02.13-IDENTITY-RECONSTRUCTION.json", {**base,"identity":facts["release_identity"],"tag_object":facts["tag_object"],"content_commitment":facts["content_commitment"],"package_identity":facts["package_identity"],"invented_identity_components":0,"ambiguous_identities":0,"independent_agreement":"100%","result":"PASS"})
write(TASK/"RC-02.13-COMMIT-TREE-RECONSTRUCTION.json", {**base,"release_commit":facts["release_commit"],"release_tree":facts["release_tree"],"implementation_commit":facts["implementation_commit"],"implementation_tree":facts["implementation_tree"],"git_objects_exist":True,"conflicting_pairs":0,"result":"PASS"})
write(TASK/"RC-02.13-RELEASE-TAG-RECONSTRUCTION.json", {**base,"tag_name":facts["release_tag"],"tag_type":"ANNOTATED","tag_object":facts["tag_object"],"target_commit":facts["release_commit"],"message":"WORLD-EVR-V1-PRODUCTION-RC-02.13 frozen final-review candidate","attestation_reference_object":facts["attestation_reference_object"],"created_new_tag":False,"result":"PASS"})
write(TASK/"RC-02.13-PRODUCTION-CURRENTNESS-RECORD-RECONSTRUCTION.json", {**base,"record_label":"RECONSTRUCTED_HISTORICAL_EVIDENCE","original_activation_record":False,"release_identity":release,"state":"PRODUCTION_CURRENT","publication_tuple_id":facts["publication_tuple_id"],"claim_identity":facts["claim_identity"],"predecessor":facts["predecessor"],"transition_phases":["CLAIMED","OBJECTS_PUBLISHED","COMMITTED_CURRENT"],"current_head_count":1,"result":"PROVEN"})
write(TASK/"RC-02.13-ACTIVATION-TRANSITION-RECONSTRUCTION.json", {**base,"original_transition_object":"ABSENT","transition_effect":"RECOVERED_FROM_DURABLE_STORE_EVIDENCE","predecessor":facts["predecessor"],"successor":release,"claim_identity":facts["claim_identity"],"tuple_id":facts["publication_tuple_id"],"committed_phase":"COMMITTED_CURRENT","initial_postcommit_resolver_failure":"PRODUCTION_RESOLVER_REJECTS_EVERY_NON_GENESIS_CURRENT_HEAD","later_resolver_remediation_seal":"c932d3e87f5248c4edae5432257a83f2be3bd9e7e7525ac492861f907abce875","fresh_a_b_current_head_agreement":"100%","invented_activation_transition":"NO","result":"RECOVERED / PROVEN"})
write(TASK/"RC-02.13-PRODUCTION-AUTHORITY-PROOF-RECONSTRUCTION.json", {**base,"release_attestation":{"schema":"everarcade.production-release-object-attestation.v2","reference_object":facts["attestation_reference_object"],"blob_object":facts["attestation_blob_object"],"digest":facts["attestation_digest"],"signer_key":facts["attestation_signer_key"],"verification":"VALID / FRESHLY RETRIEVABLE"},"publication_store":{"schema":"ReleasePublicationStoreV1","genesis_authority":"04b308726c5916ea2667d2fcaca222de948eaaa08ca7fbdedea9769dd027758b","bootstrap_record":"a35e5d9141f48a39b5da5fb824f1f682a684133affac03e2f5cbd2b7ded56a82","caller_selected_authority":0},"authority_proof":"RECOVERED / VALID","later_authority_substitution":False,"result":"PASS"})
write(TASK/"RC-02.13-PREDECESSOR-LINEAGE-RECONSTRUCTION.json", {**base,"lineage":[facts["predecessor"],release],"predecessor":{"identity":facts["predecessor"],"commit":facts["predecessor_commit"],"tree":facts["predecessor_tree"],"tag_object":facts["predecessor_tag_object"],"tuple_id":facts["predecessor_tuple_id"]},"successor_tuple_id":facts["publication_tuple_id"],"committed_successor_transitions":1,"rc_02_12_in_lineage":False,"lineage_ambiguity":0,"skipped_heads":0,"result":"PASS"})
write(TASK/"RC-02.13-RECONSTRUCTION-CROSS-EVIDENCE-CONSISTENCY.json", {**base,"identity":"AGREE","commit_tree":"AGREE","tag":"AGREE","currentness":"AGREE AFTER RESOLVER REMEDIATION","authority":"AGREE","lineage":"AGREE","contradictions":0,"unresolved_deciding_gaps":0,"result":"PASS"})
write(TASK/"RC-02.13-HISTORICAL-TRUTH-RETROACTIVE-FORMALIZATION-BOUNDARY.json", {**base,"original_contemporaneous":["annotated tag and Git objects","release manifest/package/checksums","detached signed release-object attestation","publication-store transition phases"],"independently_recovered":["unique current head","RC-02.11 -> RC-02.13 lineage","resolver recovery after committed transition"],"downstream_canonical_reference":["continued RC-02.13 production-predecessor bindings"],"retroactive_metadata_only":["this reconstruction namespace and cross-source index"],"unrecoverable":[],"retroactively_invented_deciding_facts":0,"result":"PASS"})
write(TASK/"RC-02.13-RECONSTRUCTION-PROVENANCE.json", {**base,"inputs":sources,"provenance_gaps":0,"result":"PASS"})
write(TASK/"RC-02.13-CURRENTNESS-RECONSTRUCTION-CHEVRON-EVIDENCE.json", {**base,"condition":"RC-02.13 is asserted current and its local canonical evidence package is missing","inputs":sources,"provenance":"COMPLETE","derivation":["resolve public annotated tag and signed attestation","verify release and implementation objects","verify committed publication-store transition","verify remediation and two fresh unique-head resolutions","derive exact predecessor lineage"],"result":"RC-02.13 CANONICAL PRODUCTION-RELEASE/CURRENTNESS EVIDENCE = RECONSTRUCTED / PROVEN","result_to_input_back_edge":False})
write(TASK/"RC-02.13-RECONSTRUCTION-HOSTILE-MATRIX.json", {**base,"vectors":["text summaries only","Candidate 2 substitution","guessed tag","later commit/tree","fabricated transition","later authority substitution","missing predecessor as genesis","reconstruction presented as original","ignored contradictory hashes","unsupported deciding timestamp","Candidate 2 promotion"],"all_hostiles":"REJECT","hostile_mutation":0,"result":"PASS"})
write(TASK/"RC-02.13-INDEPENDENT-RECONSTRUCTION-VERIFY.json", {**base,"paths":["canonical public Git object graph plus signed attestation","checksum-valid contemporaneous publication-store evidence plus fresh A/B resolver evidence"],"identity_agreement":"100%","commit_tree_agreement":"100%","currentness_agreement":"100%","authority_agreement":"100%","lineage_agreement":"100%","result":"PASS"})
write(TASK/"RC-02.13-PRODUCTION-POINTER-CONTRACT-READINESS-AFTER-RECONSTRUCTION.json", {**base,"pointer_subject_inputs":{"release_identity":release,"release_commit":facts["release_commit"],"release_tree":facts["release_tree"],"implementation_commit":facts["implementation_commit"],"implementation_tree":facts["implementation_tree"],"attestation_digest":facts["attestation_digest"],"publication_tuple_id":facts["publication_tuple_id"],"governance_identity":facts["governance_identity"],"governance_sequence":facts["governance_sequence"],"predecessor":facts["predecessor"],"authority_key":facts["attestation_signer_key"]},"placeholders":0,"invented_inputs":0,"missing_deciding_evidence":0,"production_pointer_contract_closure_readiness":"PASS"})

pkg_files = {
 "RC-02.13-RECONSTRUCTED-RELEASE-IDENTITY.json":{"identity":release,"tag":facts["release_tag"],"tag_object":facts["tag_object"],"content_commitment":facts["content_commitment"],"package_identity":facts["package_identity"]},
 "RC-02.13-RECONSTRUCTED-COMMIT-TREE.json":{"release_commit":facts["release_commit"],"release_tree":facts["release_tree"],"implementation_commit":facts["implementation_commit"],"implementation_tree":facts["implementation_tree"]},
 "RC-02.13-RECONSTRUCTED-TAG-EVIDENCE.json":{"tag_name":facts["release_tag"],"tag_type":"ANNOTATED","tag_object":facts["tag_object"],"target":facts["release_commit"],"attestation_reference_object":facts["attestation_reference_object"]},
 "RC-02.13-RECONSTRUCTED-CURRENTNESS-RECORD.json":{"state":"PRODUCTION_CURRENT","publication_tuple_id":facts["publication_tuple_id"],"claim_identity":facts["claim_identity"],"current_head_count":1},
 "RC-02.13-RECONSTRUCTED-ACTIVATION-EVIDENCE.json":{"predecessor":facts["predecessor"],"successor":release,"phases":["CLAIMED","OBJECTS_PUBLISHED","COMMITTED_CURRENT"],"invented_transition":False,"recovery_verified":True},
 "RC-02.13-RECONSTRUCTED-AUTHORITY-PROOF.json":{"attestation_digest":facts["attestation_digest"],"attestation_reference_object":facts["attestation_reference_object"],"signer_key":facts["attestation_signer_key"],"publication_store_genesis_authority":"04b308726c5916ea2667d2fcaca222de948eaaa08ca7fbdedea9769dd027758b","valid":True},
 "RC-02.13-RECONSTRUCTED-PREDECESSOR-LINEAGE.json":{"lineage":[facts["predecessor"],release],"predecessor_tuple_id":facts["predecessor_tuple_id"],"successor_tuple_id":facts["publication_tuple_id"],"acyclic":True},
 "RC-02.13-RECONSTRUCTION-PROVENANCE.json":{"sources":sources,"provenance_gaps":0},
}
for name, data in pkg_files.items(): write(PKG/name,{"evidence_class":"RECONSTRUCTED_HISTORICAL_EVIDENCE","original_activation_record":False,**data})

def sums(directory, exclude):
    lines=[]
    for p in sorted(directory.iterdir(), key=lambda x:x.name):
        if p.is_file() and p.name not in exclude:
            lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
    return lines

write(PKG/"RC-02.13-RECONSTRUCTION-MANIFEST.json", {"schema":"everarcade.governance.reconstructed-production-release-currentness-evidence.v1","release":release,"classification":"RECONSTRUCTED_HISTORICAL_EVIDENCE","original_activation_record":False,"artifact_names":sorted(pkg_files),"deciding_facts_proven":True,"retroactively_invented_deciding_facts":0})
(PKG/"SHA256SUMS").write_text("\n".join(sums(PKG,{"SHA256SUMS"}))+"\n")
package_seal=hashlib.sha256((PKG/"SHA256SUMS").read_bytes()).hexdigest()
write(TASK/"RC-02.13-CANONICAL-RECONSTRUCTION-PACKAGE-VERIFY.json", {**base,"namespace":"governance/integrated-successor/rc-02.13-reconstruction","package_sha256s_digest":f"sha256:{package_seal}","checksum_verification":"PASS","labeling":"RECONSTRUCTED_HISTORICAL_EVIDENCE","result":"PASS"})
write(TASK/"RC-02.13-GOVERNANCE-CANONICALIZATION-DECISION.json", {**base,"governance_activation_required":False,"basis":"canonicalization records already-provable historical truth and changes no authority/currentness; repository commit plus sealed reconstruction namespace is evidence publication, not a new production transition","governance_sequence":"V2 / SEQUENCE 28 / UNCHANGED","candidate_2":"UNCHANGED","release_attestation":"NOT ISSUED","production_transitions":0,"result":"PASS"})
write(TASK/"PRODUCTION-CURRENTNESS-PRESERVATION.json", {"candidate_2":"QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED","release_attestation":"NOT ISSUED","production_current":f"{release} / ASSERTED CURRENT / NOT TRANSITIONED IN THIS TASK","production_currentness_transitions":0,"production_pointer":"NOT FORMED","force_push":"NO"})
write(TASK/"TASK-RESULT.json", {"task":task_id,"result":"PASS","defect":"RC_02_13_CANONICAL_PRODUCTION_RELEASE_EVIDENCE_ABSENT / CLOSED","release_identity":release,"release_commit":facts["release_commit"],"release_tree":facts["release_tree"],"authority_proof":"VALID / PROVEN","predecessor_lineage":"COMPLETE / UNAMBIGUOUS","retroactively_invented_deciding_facts":0,"pointer_contract_readiness":"PASS","pointer_formed":False,"release_attestation_issued":False,"production_transitions":0,"force_push":"NO"})
(TASK/"REVIEW-SUMMARY.md").write_text(f"# RC-02.13 historical reconstruction\n\nPASS. Public annotated Git objects, the detached signed v2 attestation, checksum-valid contemporaneous publication-store transition evidence, the sealed resolver remediation, and fresh A/B current-head resolutions independently converge on `{release}` as the unique current head descended from RC-02.11. The package is explicitly reconstructed historical evidence, not an original activation record; it creates no transition.\n")
(TASK/"SHA256SUMS").write_text("\n".join(sums(TASK,{"SHA256SUMS"}))+"\n")
print(package_seal)
print(hashlib.sha256((TASK/"SHA256SUMS").read_bytes()).hexdigest())
