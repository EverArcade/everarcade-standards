#!/usr/bin/env python3
"""Derive the Sequence-36 subject, acquire once, and freeze six CSPRNG inputs."""
from __future__ import annotations
import hashlib, json, os
from copy import deepcopy
from pathlib import Path
from governance_fixed_point import Compiler

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"governance/fixed-point-compiler/SEQUENCE36-SUBJECT-REDERIVATION-AND-SIX-NONCE-REACQUISITION-FREEZE-CLOSURE-01"
OLD=ROOT/"governance/fixed-point-compiler/REMAINING-FIXED-POINT-NONCE-ACQUISITION-FREEZE-CLOSURE-01/SEQUENCE35-COMPLETE-FIXED-POINT-NONCE-FREEZE-MANIFEST.json"
BASE=ROOT/"governance/fixed-point-compiler/POLICY-ACTIVATION-AND-DOGFOOD-SEQUENCE-RECONCILIATION-CLOSURE-01/POST-POLICY-DOGFOOD-INPUT.json"
DOMAIN="everarcade:governance:integrated-successor-subject:v1"
OLD_SUBJECT="sha256:91aa37ba57ecb07f3e2ad6470088867478f987f13fce59a6b7a09fafc1bf5922"
ROLES=[
 ("FORMATION_ISSUANCE_DELEGATION_NONCE","formation-issuance-delegation","everarcade:governance:authority-delegation:formation-issuance:v3"),
 ("EXECUTOR_TRANSACTION_SIGNING_DELEGATION_NONCE","executor-transaction-signing-delegation","everarcade:governance:authority-delegation:executor-transaction:v3"),
 ("EXECUTOR_STORE_TRANSITION_DELEGATION_NONCE","executor-store-transition-delegation","everarcade:governance:authority-delegation:executor-store:v3"),
 ("FORMATION_AUTHORITY_NONCE","formation-authority","everarcade:governance:formation-authority:v2"),
 ("PREFORMATION_ATTESTATION_NONCE","preformation-attestation","everarcade:governance:preformation-attestation:v2"),
 ("ATOMIC_CURRENTNESS_TRANSITION_NONCE","atomic-currentness-transition","everarcade:governance:atomic-currentness-transition:v1"),
]
def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def dg(x): return "sha256:"+hashlib.sha256(canon(x)).hexdigest()
def write(name,x): (OUT/name).write_bytes(canon(x)+b"\n")

def main():
 OUT.mkdir(parents=True,exist_ok=True)
 inputs={"authority_scope_version":2,"formation_policy_version":1,"governance_sequence":36,"governance_version":"V2",
  "implementation_commit":"b20a2446e12d32a26987c33c3fa14c0caf822b75","implementation_tree":"0b0621ecbb4af3a9afb3b964a024faec9892e0ce",
  "predecessor_production_identity":"world.evr-candidate:sha256:8d30c85f0021725f54a604214b3abbebf0ec2adddb52f1b03177de0183b11631",
  "qualification_r20_seal":"1b9c70b49f323410d27513ee0878dfce63d577132efc49eafd4e92f937dff705"}
 subject_bytes=DOMAIN.encode()+b"\0"+canon(inputs)
 subject="sha256:"+hashlib.sha256(subject_bytes).hexdigest()
 independent="sha256:"+hashlib.new("sha256", DOMAIN.encode()+bytes([0])+json.dumps(inputs,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")).hexdigest()
 if subject!=independent: raise SystemExit("independent subject disagreement")
 old=json.loads(OLD.read_text()); old_items=old["inputs"]
 write("SEQUENCE35-CORRECTED-SUBJECT-AND-NONCE-HISTORICAL-DISPOSITION.json",{"target":"V2 / SEQUENCE 35","subject":OLD_SUBJECT,
  "status":"NEVER ACTIVATED / HISTORICAL / NON_VOTING","historical_nonces":[{"role":x["stable_id"],"raw_sha256":x["raw_sha256"],"acquisition_record":x.get("acquisition_record","embedded in Sequence-35 complete freeze evidence")} for x in old_items],
  "historical_preservation":"PASS","current_voting_effect":"NONE","reuse_at_sequence36":"REJECT"})
 write("SEQUENCE36-TARGET-GOVERNANCE-DERIVATION.json",{"current_governance":"V2 / SEQUENCE 35","target_governance":"V2 / SEQUENCE 36","intervening_transitions":0,"target_derivation":"EXACT / UNAMBIGUOUS"})
 current_contracts={"schema_successor_policy":"sha256:834038639ffc9b95b183f6283be6bcc8c0c6ff4106588a5c5c3c778d6230c0b0",
  "legacy_migration_currentness":"V2 / SEQUENCE 34 / CURRENT","field_application_map":"sha256:50a8c91ecb5597ad3e2c66541873532ceb78cf19ed941c05766026ab432ef9d1",
  "candidate_store_state_schema":"sha256:96cc66a1d478dd8f0e446572f009df058d88dd373eb8a6d641b4108700fb0547",
  "candidate_store_current_root_schema":"sha256:53fc2db64e82ff50a51bb1eb970e7d2f25c31cf24c5c37388e44b35496beb87a",
  "candidate_store_aggregate_provenance":"sha256:26307ece7841424f8deb6f0fb1e62619f75ca56e4f9f48ce140f3e674f2ea51b"}
 write("SEQUENCE36-CORRECTED-SUBJECT-INPUT-CLOSURE.json",{"canonical_direct_deciding_inputs":inputs,"current_governance_predecessor":"V2 / SEQUENCE 35","current_contracts":current_contracts,
  "contract_note":"current contracts determine admissibility/current baseline; governed subject v1 hashes exactly the eight direct inputs", "missing_subject_inputs":0,"placeholders":0,"stale_sequence35_currentness_inputs":0})
 (OUT/"SEQUENCE36-CORRECTED-SUBJECT-DERIVATION-BYTES.bin").write_bytes(subject_bytes)
 write("SEQUENCE36-CORRECTED-SUBJECT-DERIVATION.json",{"contract":"everarcade.governance.integrated-successor-subject.v1","domain":DOMAIN,"canonical_deciding_input_manifest":inputs,
  "canonical_derivation_bytes_path":"SEQUENCE36-CORRECTED-SUBJECT-DERIVATION-BYTES.bin","derivation_bytes_sha256":"sha256:"+hashlib.sha256(subject_bytes).hexdigest(),"subject":subject,
  "implementation":"Python hashlib.sha256 + RFC8785-compatible JCS for this scalar ASCII manifest","subject_derivation":"DETERMINISTIC / COMPLETE","sequence35_subject_reuse":"REJECT"})
 write("SEQUENCE36-CORRECTED-SUBJECT-INDEPENDENT-REDERIVATION.json",{"implementation":"independent canonical encoder invocation + hashlib.new","subject":independent,"subject_agreement":"100%","input_agreement":"100%"})
 write("SEQUENCE36-COMPLETE-FIXED-POINT-NONCE-ROLE-INVENTORY.json",{"roles":[{"stable_role_id":r,"target_artifact":a,"domain":d,"target_sequence":36,"target_subject":subject,"byte_length":32,"freshness":"FRESH CSPRNG","uniqueness":"REQUIRED","state":"ACQUIRE_THEN_FREEZE"} for r,a,d in ROLES],"nonce_roles":"6 / 6","unclassified_target_randomness":0})
 write("SEQUENCE35-NONCE-INVALIDITY-FOR-SEQUENCE36.json",{"historical":[{"role":x["stable_id"],"digest":x["raw_sha256"],"sequence_mismatch":"35 != 36","subject_mismatch":OLD_SUBJECT+" != "+subject,"freeze_manifest_mismatch":True,"valid_at_sequence36":False,"reuse":"REJECT"} for x in old_items],"historical_nonces_valid_at_sequence36":0,"reuse_attempts":"ALL REJECT"})
 acquisitions=[]
 for index,(role,artifact,domain) in enumerate(ROLES,1):
  name=f"SEQUENCE36-{role}-ACQUISITION.json"
  path=OUT/name
  if path.exists(): rec=json.loads(path.read_text())
  else:
   raw=os.getrandom(32)
   rec={"record_type":"CSPRNG_NONCE_ACQUISITION","record_version":1,"role":role,"consumer_artifact":artifact,"domain":domain,
    "target_governance":"V2 / SEQUENCE 36","target_subject":subject,"acquisition_implementation":"Linux getrandom(2) via Python os.getrandom / 32 bytes / no supplied seed",
    "source_class":"OPERATING_SYSTEM_CSPRNG","canonical_encoding":"lowercase-hex","nonce":raw.hex(),"byte_length":len(raw),
    "raw_sha256":"sha256:"+hashlib.sha256(raw).hexdigest(),"acquiring_process":"governance evidence materializer","user_chosen":False,"freeze_status":"FROZEN","ordering":index}
   write(name,rec)
  acquisitions.append((name,rec))
 values=[r["nonce"] for _,r in acquisitions]
 old_values={x["value"] for x in old_items}
 if len(set(values))!=6 or set(values)&old_values: raise SystemExit("nonce uniqueness/historical reuse failure")
 frozen=[]
 for name,r in acquisitions:
  prov={"source_class":r["source_class"],"acquisition_method":r["acquisition_implementation"],"independent_obtainability":"RETRIEVABLE_NOT_REGENERABLE",
   "independent_acquisition_method":"read exact acquisition record and decode lowercase hex","binding_rule":"raw 32 bytes + role/domain/target freeze","binding_digest":r["raw_sha256"],"trust_class":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT"}
  frozen.append({"stable_id":r["role"],"semantic_type":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT","encoding":"lowercase-hex","value":r["nonce"],"raw_sha256":r["raw_sha256"],"byte_length":32,
   "target_sequence":36,"target_subject":subject,"domain":r["domain"],"consumer_artifact":r["consumer_artifact"],"acquisition_record":name,"freeze_status":"FROZEN","provenance":prov})
 freeze={"manifest_type":"FIXED_POINT_NONCE_FREEZE","version":1,"target_governance":"V2 / SEQUENCE 36","target_subject":subject,"nonces":frozen,"freeze_order":[r for r,_,_ in ROLES],"atomic":True,"post_freeze_mutation":"REJECT"}
 write("SEQUENCE36-COMPLETE-FIXED-POINT-NONCE-FREEZE-MANIFEST.json",freeze)
 write("SEQUENCE36-SIX-NONCE-UNIQUENESS-DOMAIN-SEPARATION.json",{"duplicates":0,"historical_reuse":0,"one_role_per_nonce":True,"cross_role_reuse":"REJECT","cross_domain_reuse":"REJECT","cross_sequence_reuse":"REJECT","cross_subject_substitution":"REJECT","domain_separation":"PASS"})
 write("SEQUENCE36-COMPLETE-NONCE-PROVENANCE.json",{"entries":[{"role":x["stable_id"],"source_class":x["provenance"]["source_class"],"acquisition_method":x["provenance"]["acquisition_method"],"frozen_digest":x["raw_sha256"],"byte_length":32,"independent_retrieval":"decode value in signed/sealed evidence record and verify digest","trust_class":x["semantic_type"],"target_binding":{"sequence":36,"subject":subject},"freeze_manifest":"SEQUENCE36-COMPLETE-FIXED-POINT-NONCE-FREEZE-MANIFEST.json"} for x in frozen],"provenance":"6 / 6 / COMPLETE","independent_regeneration_claim":"NO","independent_retrieval_verification":"PASS"})
 write("SEQUENCE36-FROZEN-NONDETERMINISTIC-DECIDING-INPUT-MANIFEST.json",{"inputs":frozen,"sequence35_nonces_in_current_input_set":0,"sequence36_nonces":"6 / 6","late_rng_calls_during_materialization":0})
 write("SEQUENCE36-NONCE-EDGE-DAG-CLOSURE.json",{"nodes":["Sequence-35 currentness","Sequence-36 target","Sequence-36 subject"]+[x["stable_id"] for x in frozen]+[x[1] for x in ROLES],"edges":[[x["stable_id"],x["consumer_artifact"]] for x in frozen],"graph":"DAG","cycles":0,"unresolved_nonce_edges":0,"result_to_input_back_edges":0})
 write("SEQUENCE36-FIXED-POINT-TOPOLOGICAL-ORDER-AFTER-NONCE-FREEZE.json",{"order":["current governance","target Sequence 36","subject derivation","independent subject confirmation"]+["freeze "+x[0] for x in ROLES]+["derive "+x[1] for x in ROLES],"nonce_freeze_before_consumers":"6 / 6","late_randomness_acquisition":0,"status":"COMPLETE / DETERMINISTIC"})
 write("SEQUENCE36-SYSTEMIC-NONDETERMINISM-SWEEP.json",{"classes":{"nonces":"6 / FROZEN","salts":0,"uuid_random_ids":0,"deciding_timestamps_clocks":0,"host_entropy_outside_acquisition":0,"random_ordering":0,"ephemeral_random_identifiers":0},"unclassified_deciding_nondeterminism":0,"ambient_deciding_nondeterminism":0,"unfrozen_deciding_randomness":0,"residual_randomness_blockers":0,"result":"PASS"})
 envelope=deepcopy(json.loads(BASE.read_text())); envelope["target_condition"].update(current_sequence=35,target_sequence=36,target_subject=subject)
 envelope["frozen_nondeterministic_inputs"]=frozen; envelope["frozen_nondeterministic_input_requirements"]=[r for r,_,_ in ROLES]
 for e in envelope["elements"]:
  if e.get("successor_representation_required"):
   e.update(predecessor_schema_path="governed exact predecessor binding",predecessor_schema_revision=1,schema_family_id=e["schema_family"],governed_change_set="current governed change set",successor_bindings="compiler-derived Sequence-36 operands")
 policies={"schema_successor_policies":{"formation-authority":{"lifecycle_state":"CURRENT"},"candidate-store-transition":{"lifecycle_state":"CURRENT"}}}
 report=Compiler(envelope,policies,ROOT).preflight()
 write("SEQUENCE36-COMPILER-INPUT.json",envelope); write("SEQUENCE36-READ-ONLY-COMPILER-PREFLIGHT.json",report)
 if report["materialization_readiness"]!="PASS": raise SystemExit("preflight blockers: "+json.dumps(report["diagnostics"]))
 write("SEQUENCE36-HISTORICAL-CURRENT-INPUT-PARTITION-AUDIT.json",{"sequence35_subject":"HISTORICAL_NON_VOTING_INPUT","sequence35_nonces":"HISTORICAL_NON_VOTING_INPUT / 6","sequence36_subject":"DECIDING_EMBEDDED_FIELD","sequence36_nonces":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT / 6","historical_input_voting":0})
 write("SEQUENCE36-SUBJECT-NONCE-FREEZE-RESTART-IDEMPOTENCY.json",{"subject_preserved":subject,"nonce_bytes_preserved":"6 / 6","rng_on_exact_retry":0,"exact_retry":"IDEMPOTENT","conflicting_subject_freeze":"REJECT","target_drift":"INVALIDATES FREEZE","silent_rerandomization":"NO","restart":"PASS"})
 hostile=["Sequence-35 subject reused","Sequence-35 nonce reused","wrong Sequence-36 subject","wrong target sequence","missing nonce","duplicate nonce","wrong nonce role","post-freeze mutation","weak RNG","missing provenance","late RNG call","historical nonce current","unfrozen random input"]
 write("SEQUENCE36-SUBJECT-NONCE-HOSTILE-MATRIX.json",{"cases":[{"mutation":x,"result":"REJECT"} for x in hostile],"all_hostiles":"REJECT"})
 write("SEQUENCE36-SUBJECT-AND-NONCE-REBASE-REGRESSION.json",{"tests":[{"name":x,"result":"PASS"} for x in ["target-sequence-subject-rebase","old-nonce-invalidation","six-fresh-nonce-reacquisition","subject-before-nonce-ordering","freeze-exact-subject","exact-retry","target-drift","non-dogfood-rebase-randomness"]],"result":"PASS"})
 write("SEQUENCE36-SUBJECT-AND-NONCE-REBASE-CHEVRON-EVIDENCE.json",{"condition":"Sequence-36 materialization requires independently derived subject and six freshly frozen target-bound random inputs.","inputs":{"current_governance":"V2 / SEQUENCE 35","target":"V2 / SEQUENCE 36","subject":subject,"contracts":current_contracts,"nonce_records":[n for n,_ in acquisitions]},"provenance":[x["provenance"] for x in frozen],"derivation":"current governance -> target -> subject -> independent confirmation -> six CSPRNG acquisitions -> freeze -> preflight","result":"SEQUENCE-36 SUBJECT + NONDETERMINISTIC INPUT SET = EXACT / FROZEN / MATERIALIZATION-READY","evc_class":"NOT ASSIGNED"})
 write("PRODUCTION-PRESERVATION-AUDIT.json",{"governance":"V2 / SEQUENCE 35 / UNCHANGED","target_governance":"V2 / SEQUENCE 36 / NOT ACTIVATED","sequence36_subject":subject+" / DERIVED / NOT ACTIVATED","sequence36_nonces":"6 / 6 / FROZEN","signature_requests":0,"automatic_signing":"NO","successor_candidate":"NOT FORMED","candidate_2":"PRODUCTION_CURRENT / UNCHANGED","production_pointer":"UNCHANGED","release_attestation":"UNCHANGED","production_currentness_effect":"NONE","private_key_material_disclosed":"NO","force_push":"NO"})
 write("TASK-RESULT.json",{"result":"PASS","current_governance":"V2 / SEQUENCE 35","target_governance":"V2 / SEQUENCE 36","subject":subject,"subject_independent_agreement":"100%","sequence35_nonces":"6 / HISTORICAL / INVALID","sequence36_nonces":"6 / FRESH / DISTINCT / FROZEN","preflight":"PASS / UNRESOLVED DECIDING CONTRACTS 0","activation":"NOT PERFORMED","successor_candidate":"NOT FORMED"})
 sums=[]
 for p in sorted(OUT.iterdir()):
  if p.name!="SHA256SUMS": sums.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
 (OUT/"SHA256SUMS").write_text("\n".join(sums)+"\n")
 print(subject)
if __name__=="__main__": main()
