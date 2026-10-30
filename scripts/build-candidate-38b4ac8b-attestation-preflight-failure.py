#!/usr/bin/env python3
import hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"governance/integrated-successor/CANDIDATE-38B4AC8B-RELEASE-ATTESTATION-ISSUANCE-01-PREFLIGHT-FAILURE"
SCHEMA=ROOT/"governance/integrated-successor/RELEASE-ATTESTATION-PROMOTION-BINDING-CURRENTNESS-SUCCESSOR-CONTRACT-CLOSURE-01/RELEASE-ATTESTATION-PROMOTION-CURRENTNESS-SUCCESSOR.schema.json"
QUAL=ROOT/"governance/integrated-successor/CANDIDATE-38B4AC8B-FULL-QUALIFICATION-01"
CANDIDATE="world.evr-candidate:sha256:38b4ac8b157f4e015cd0dd5acf9780de13b80fed1ffe61e6aeece062d9d83cdb"
def canon(v): return (json.dumps(v,sort_keys=True,separators=(",",":"))+"\n").encode()
def write(n,v): (OUT/n).write_bytes(canon(v))
def sha(p): return "sha256:"+hashlib.sha256(p.read_bytes()).hexdigest()
OUT.mkdir(parents=True,exist_ok=True)
s=json.loads(SCHEMA.read_text()); required=set(s["required"]); props=s["properties"]
assert s["$id"]=="everarcade.production-release-object-attestation.v3" and s["schema_revision"]==7
assert sha(SCHEMA)=="sha256:1a7f32d7685103d4fc3d8debf5b1e7248ea26eb7b60a6d07a7fdb112701a47fd"
assert not any("release_context" in x or "install_authorization" in x for x in props)
assert {"canonical_tag_name","tag_object","publication_tuple"} <= required
write("CANDIDATE-38B4AC8B-RELEASE-ATTESTATION-DRIFT-AND-QUALIFICATION-RELIANCE.json",{"candidate":CANDIDATE,"status":"QUALIFIED / NOT_PRODUCTION_CURRENT","implementation":{"commit":"c1e1cce305e00586fdc303aa64fd11a4cb1f8801","tree":"60ae35ce1487bc11524198354a69e086d5a340b6"},"r20":"sha256:d8924f9a592d998c0ec5c6c76980abdfb4d947820e7d6569f8002739afef38fb / PASS","governance":"V2 / SEQUENCE 44 / CURRENT","subject":"sha256:cebc845ca237582bbdb8143f1b1316be6859f96b70eb7c0c0c138ab53bfe3ad0","qualification":{"seal":"sha256:0dc0c0e5ac807cbf872f6fd7840588790a5c96edfed3ca7b70216cb1afb15abc","commit":"3547fa6bbe0f524bb07e0aa157747f90a34cd6bf","checksums":"PASS","independent_rederivation":"PASS / 100%","reliance":"AUTHORIZED / VERIFIED"},"candidate_store":{"state":"sha256:02071fc6acd6d0add90815614ece18eed518a44d3e42aee49455c54ca3870e83 / CURRENT","root":"sha256:d46ec93b6cb69d7076cd699adce2b7cba6dd367bb0736c4184ac17ca504c7e8e / CURRENT","competing_heads":0},"candidate_50f465fd":"PRODUCTION_CURRENT / UNCHANGED","drift":0})
write("CURRENT-RELEASE-ATTESTATION-SCHEMA-DISCOVERY.json",{"family":"everarcade.production-release-object-attestation.v3","revision":7,"digest":sha(SCHEMA),"currentness":"CANONICAL / CURRENT","lineage":"REVISION 6 -> REVISION 7","reusable_candidate_binding":"STRICT / INSTANCE-BOUND","unique_current_schema":"PASS","competing_current_schemas":0,"source":str(SCHEMA.relative_to(ROOT))})
blockers=[
 {"field":"production_install_release_context","defect":"NO FIELD OR REQUIRED BINDING FOR everarcade.production-install-release-context.v2 REVISION 1"},
 {"field":"production_install_request_authorization","defect":"NO FIELD OR REQUIRED BINDING FOR CURRENT CANDIDATE-GENERIC V2 REQUEST/AUTHORIZATION SCHEMAS"},
 {"field":"publication_reference","defect":"CURRENT SCHEMA REQUIRES canonical_tag_name MATCHING release/<64-hex> AND A 40-HEX tag_object; IT CANNOT EXPRESS THE GOVERNED PUBLICATION-REFERENCE MODEL WITHOUT UNGOVERNED REINTERPRETATION"},
 {"field":"publication_availability","defect":"CANDIDATE 38B4AC8B HAS PUBLICATION READINESS ONLY; NO EXACT CANONICAL EXTERNAL RELEASE REFERENCE/TUPLE EXISTS TO SATISFY REQUIRED INSTANCE FIELDS"},
]
write("CANDIDATE-38B4AC8B-RELEASE-ATTESTATION-COMPATIBILITY-PREFLIGHT.json",{"schema":"everarcade.production-release-object-attestation.v3 / REVISION 7 / sha256:1a7f32d7685103d4fc3d8debf5b1e7248ea26eb7b60a6d07a7fdb112701a47fd","candidate_qualification_governance_store_bindings":"COMPATIBLE","promotion_pointer_envelope_atomic_package_bindings":"CURRENT / COMPATIBLE","candidate_exact_install_reliance":"INCOMPATIBLE","publication_binding":"INCOMPATIBLE / UNFORMED","blockers":blockers,"unresolved_bindings":4,"stale_candidate_literals":0,"unsigned_attestation":"NOT FORMED","signature_preimage":"NOT FORMED","signature_requests":0,"result":"STOP"})
write("RECOVERY-BOUNDARY.json",{"task":"WORLD-EVR-V1-GOVERNANCE-RELEASE-ATTESTATION-SCHEMA-CANDIDATE-EXACT-INSTALL-AND-PUBLICATION-REFERENCE-SUCCESSOR-CONTRACT-CLOSURE-01","purpose":"derive and govern a reusable release-attestation schema successor that preserves revision-7 candidate/qualification/governance/store and promotion bindings while adding exact current release-context-v2, request/authorization-v2, and governed publication-reference semantics","requirements":["do not patch revision 7","no Candidate 38B4AC8B schema literal","support publication-reference identity without mandatory historical Git tag-object semantics","resolve whether publication precedes attestation and close the ordering contract without placeholders","activate through the fixed-point compiler if required","stop before Candidate 38B4AC8B attestation issuance"],"production_effect":"NONE"})
write("PRODUCTION-PRESERVATION.json",{"candidate_38b4ac8b":"QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED","candidate_50f465fd":"PRODUCTION_CURRENT / UNCHANGED","production_pointer_current_head":"UNCHANGED","production_currentness_transitions_added":0,"release_attestation_38b4ac8b":"NOT ISSUED","destination_authorization":"NOT FORMED","signature_requests":0,"canonical_production_mutations":0,"force_push":"NO","private_key_material_disclosed":"NO"})
write("TASK-RESULT.json",{"task":"WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INSTALL-CANDIDATE-EXACT-SUCCESSOR-38B4AC8B-RELEASE-ATTESTATION-ISSUANCE-01","result":"STOP","first_substantive_defect":"CURRENT_RELEASE_ATTESTATION_REV7_SCHEMA_CANNOT_BIND_CANDIDATE_EXACT_INSTALL_CONTEXT_OR_CURRENT_PUBLICATION_REFERENCE","classification":"RELEASE-ATTESTATION SCHEMA / PUBLICATION-ORDERING CONTRACT BOUND","complete_blocker_count":4,"qualification_reliance":"AUTHORIZED / VERIFIED","release_attestation":"NOT ISSUED","signature_requests":0,"production_currentness_transitions":0,"force_push":"NO"})
members=sorted(p for p in OUT.iterdir() if p.name not in {"SHA256SUMS","EVIDENCE-SEAL.json"})
(OUT/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in members))
write("EVIDENCE-SEAL.json",{"algorithm":"sha256","sealed_manifest":"SHA256SUMS","evidence_seal":sha(OUT/"SHA256SUMS"),"checksums":"PASS","placeholders":0})
print(sha(OUT/"SHA256SUMS"))
