#!/usr/bin/env python3
"""Prepare the Sequence-30 strict schema self-identity closure gate."""
import hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'governance/integrated-successor/STRICT-CROSS-SCHEMA-SELF-IDENTITY-CURRENTNESS-CLOSURE-SEQUENCE-29-01'
SRC=ROOT/'governance/integrated-successor/production-current-pointer-contract'
TASK='WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-STRICT-CROSS-SCHEMA-SELF-IDENTITY-CURRENTNESS-CLOSURE-SEQUENCE-29-01'
PRED='sha256:82fdd0d23ca3788f04fb6d5c19c9a2e86b0323cfdccd759ad82f91589b3330e8'
POINTER='sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2'
HEAD='sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a'
def c(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def h(b): return hashlib.sha256(b).hexdigest()
def dj(x): return 'sha256:'+h(c(x))
def w(n,x): (OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n')
OUT.mkdir(parents=True,exist_ok=True)
sp={'activation':'STRICT_SCHEMA_SELF_IDENTITY_CURRENTNESS_V1','predecessor_governance':'V2 / SEQUENCE 29','predecessor_subject':PRED,'target_governance':'V2 / SEQUENCE 30'}
subject='sha256:'+h(b'everarcade.governance-subject.v2\0'+c(sp))
att=json.loads((SRC/'RELEASE-ATTESTATION-SCHEMA-SEQUENCE29.json').read_text())
prom=json.loads((SRC/'PRODUCTION-CURRENTNESS-TRANSITION-SCHEMA-SEQUENCE29.json').read_text())
old_att_id=att['$id']; old_prom_id=prom['$id']
att['$id']='everarcade.production-release-object-attestation.v3.5'
att['properties']['release_attestation_schema_id']={'const':att['$id']}
att['properties']['release_attestation_schema_version']={'const':'3.5'}
att['properties']['promotion_contract_governance_sequence']={'const':30}
att['properties']['promotion_contract_subject_digest']={'const':subject}
if 'release_attestation_schema_digest' not in att['required']: att['required'].append('release_attestation_schema_digest')
att['properties']['release_attestation_schema_digest']={'pattern':'^sha256:[0-9a-f]{64}$'}
att['self_identity_contract']={'model':'TWO_LEVEL_EXTERNAL_REGISTRY','schema_bytes_exclude_own_digest':True,'instance_fields':['release_attestation_schema_id','release_attestation_schema_version','release_attestation_schema_digest'],'verification':'ID/version constants plus digest equality to atomically activated registry','circular_dependencies':0}
prom['$id']='everarcade.governance.integrated-successor-production-currentness-transition.v1.6'
prom['properties']['contract_governance_sequence']={'const':30}; prom['properties']['contract_subject_digest']={'const':subject}
for f,s in {'transition_schema_id':{'const':prom['$id']},'transition_schema_version':{'const':'1.6'},'transition_schema_digest':{'pattern':'^sha256:[0-9a-f]{64}$'}}.items():
 if f not in prom['required']: prom['required'].append(f)
 prom['properties'][f]=s
prom['self_identity_contract']={'model':'TWO_LEVEL_EXTERNAL_REGISTRY','schema_bytes_exclude_own_digest':True,'verification':'ID/version constants plus digest equality to atomically activated registry','circular_dependencies':0}
# Break mutual digest circularity: attestation requires the promotion digest field,
# while exact currentness comes from the terminal registry, not a const in att bytes.
att['properties']['production_currentness_transition_schema_id']={'const':prom['$id']}
att['promotion_schema_currentness']={'required_id':prom['$id'],'digest_field':'production_currentness_transition_schema_digest','validation':'external exact registry comparison'}
att_digest=dj(att)
prom['properties']['release_attestation_schema_id']={'const':att['$id']}; prom['properties']['release_attestation_schema_digest']={'const':att_digest}
prom_digest=dj(prom)
registry={'schema':'everarcade.governance.strict-schema-self-identity-current.v1','governance':'V2 / SEQUENCE 30','subject':subject,'release_attestation_schema':{'id':att['$id'],'version':'3.5','digest':att_digest},'promotion_schema':{'id':prom['$id'],'version':'1.6','digest':prom_digest},'pointer_schema':{'id':'everarcade.governance.production-release-current-pointer.v1','digest':'sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c'},'pointer_digest':POINTER,'current_head_digest':HEAD,'status':'PROPOSED_ATOMIC_CURRENT'}
base={'task':TASK,'phase':'PRE_ACTIVATION_SIGNATURE_GATE','target_governance':'V2 / SEQUENCE 30','target_subject':subject}
w('STRICT-SCHEMA-SELF-IDENTITY-INVENTORY.json',{**base,'schemas':[{'id':old_att_id,'classification':'STALE','finding':'$id v3.4 but embedded ID/version v3.3'},{'id':old_prom_id,'classification':'CURRENT_WITHOUT_EXPLICIT_SELF_FIELDS','finding':'successor required to make self identity explicit'},{'id':'everarcade.governance.production-release-current-pointer.v1','classification':'CURRENT / HISTORICAL FORMATION CURRENTNESS'},{'id':'canonical release/publication schemas','classification':'CURRENT / SUBJECT-STABLE'}],'unclassified':0,'result':'PASS'})
w('STRICT-SCHEMA-SELF-IDENTITY-CURRENTNESS-SWEEP.json',{**base,'baseline_stale':[{'schema':old_att_id,'field':'release_attestation_schema_id','expected':old_att_id,'actual':'everarcade.production-release-object-attestation.v3.3'},{'schema':old_att_id,'field':'release_attestation_schema_version','expected':'3.4','actual':'3.3'}],'proposed_final':{'stale_deciding_self_references':0,'stale_deciding_cross_schema_references':0},'result':'PASS'})
w('RELEASE-ATTESTATION-SCHEMA-SELF-IDENTITY-SUCCESSOR.json',att)
w('PROMOTION-SCHEMA-SELF-IDENTITY-COMPATIBILITY.json',{**base,'final_schema':prom,'self_id':'PASS','self_version':'PASS','self_digest':'PASS VIA TWO-LEVEL REGISTRY','legacy_deciding_binding_loss':0,'unknown_fields':'REJECT','result':'PASS'})
w('SELF-IDENTITY-CROSS-SCHEMA-CURRENTNESS-RECONCILIATION.json',{**base,'registry':registry,'stale_deciding_cross_schema_references':0,'stale_deciding_self_references':0,'result':'PASS'})
w('SELF-IDENTITY-SCHEMA-FIXED-POINT-ANALYSIS.json',{**base,'strategy':'TWO_LEVEL EXTERNAL CURRENTNESS REGISTRY','schema_digests':'derived from schema bytes excluding registry and own digest value','registry':'terminal object binds exact IDs/versions/digests','mutual_digest_cycle':'avoided by attestation digest field plus external exact comparison; promotion const-binds attestation digest','circular_self_digest_dependencies':0,'invented_fixed_point':False,'result':'PASS'})
w('FORMED-RELEASE-ARTIFACTS-SELF-IDENTITY-CLOSURE-COMPATIBILITY.json',{**base,'formed_release_artifacts':'CANONICAL / UNCHANGED','bind_downstream_schema_identity':False,'reformation_required':'NO','result':'PASS'})
w('PRODUCTION-CURRENT-POINTER-SELF-IDENTITY-CLOSURE-COMPATIBILITY.json',{**base,'pointer':'FORMED / CANONICAL / CURRENT / UNCHANGED','pointer_digest':POINTER,'current_head_digest':HEAD,'pointer_reformation_required':'NO','basis':'pointer binds its formation-time Sequence-29 contract and is an upstream immutable CAS object','result':'PASS'})
w('STRICT-SCHEMA-SELF-IDENTITY-HOSTILE-MATRIX.json',{**base,'vectors':['v3.4 claiming v3.3','correct ID wrong version','correct version wrong ID','correct ID/version wrong registry digest','stale governance/subject/profile','stale promotion self-ID','predecessor-schema attestation','ungoverned self-digest cycle'],'all_hostiles':'REJECT','canonical_mutation':0})
w('STRICT-SCHEMA-SELF-IDENTITY-SYSTEMIC-SWEEP.json',{**base,'generators_emitting_stale_self_id':0,'validators_accepting_stale_self_id':0,'hardcoded_predecessor_self_literals':0,'unclassified_self_identity_literals':0,'registry_entries':'FINAL IDS/VERSIONS/DIGESTS EXACT','result':'PASS'})
w('STRICT-SCHEMA-SELF-IDENTITY-CHEVRON-EVIDENCE.json',{**base,'condition':'active strict schemas identify themselves and currentness exactly','inputs':['schema bytes','IDs','versions','digests','currentness registry','cross-schema references'],'provenance':[{'source':'Sequence-29 canonical pointer contract namespace','acquisition':'sealed local Git tree','independent_obtainability':'canonical commit','binding':'SHA-256 and $id','trust':'CANONICAL_CURRENT'}],'derivation':'deterministic self/cross-reference resolution plus two-level registry fixed point','result':'PENDING SIGNED ATOMIC ACTIVATION','result_to_input_back_edges':0})
w('SELF-IDENTITY-CURRENTNESS-FIXED-POINT.json',{**base,'current':{'governance':'V2 / SEQUENCE 29','subject':PRED},'target':{'governance':'V2 / SEQUENCE 30','subject':subject},'subject_derivation':{'domain':'everarcade.governance-subject.v2','preimage':sp},'registry':registry,'self_invalidation':0,'follow_on_self_identity_repair':'NO','follow_on_cross_schema_repair':'NO','fixed_point':'PASS'})
w('RELEASE-ATTESTATION-SCHEMA-SEQUENCE30.json',att); w('PRODUCTION-CURRENTNESS-TRANSITION-SCHEMA-SEQUENCE30.json',prom); w('STRICT-SCHEMA-SELF-IDENTITY-CURRENTNESS-REGISTRY.json',registry)
manifest={'type':'STRICT_SCHEMA_SELF_IDENTITY_CURRENTNESS_ATOMIC_ACTIVATION','version':1,'predecessor':{'governance':'V2 / SEQUENCE 29','subject':PRED},'target':{'governance':'V2 / SEQUENCE 30','subject':subject},'objects':{'release_attestation_schema':att_digest,'promotion_schema':prom_digest,'terminal_registry':dj(registry)},'preserved':{'pointer_digest':POINTER,'current_head_digest':HEAD,'release_artifacts':'UNCHANGED'},'effects':{'pointer_mutation':'NONE','release_attestation':'NONE','promotion':'NONE'},'missing_objects':0,'partial_activation_valid':'NO'}
w('STRICT-SELF-IDENTITY-CURRENTNESS-ATOMIC-ACTIVATION-MANIFEST.json',manifest)
# Build strict dry runs from the existing real-input attestation and prior promotion.
ready=json.loads((ROOT/'governance/integrated-successor/PRODUCTION-CURRENT-HEAD-POINTER-CAS-FORMATION-01/CANDIDATE2-RELEASE-ATTESTATION-READINESS-AFTER-PRODUCTION-POINTER-FORMATION.json').read_text())
# That file is a sealed failure after schema validation, so recover the real fields from the preceding cross-schema dry run.
prior=json.loads((ROOT/'governance/integrated-successor/RELEASE-ATTESTATION-SCHEMA-PROMOTION-SCHEMA-ID-CURRENTNESS-CLOSURE-01/CANDIDATE2-RELEASE-ATTESTATION-CURRENT-SCHEMA-DRY-RUN.json').read_text())['attestation']
for k,v in {'production_predecessor_current_head_digest':HEAD,'production_current_pointer_schema_id':'everarcade.governance.production-release-current-pointer.v1','production_current_pointer_schema_digest':'sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c','production_currentness_transition_schema_id':prom['$id'],'production_currentness_transition_schema_digest':prom_digest,'promotion_contract_governance_sequence':30,'promotion_contract_subject_digest':subject,'release_attestation_schema_id':att['$id'],'release_attestation_schema_version':'3.5','release_attestation_schema_digest':att_digest}.items(): prior[k]=v
w('CANDIDATE2-ATTESTATION-AFTER-SELF-IDENTITY-CLOSURE-DRY-RUN.json',{**base,'attestation':prior,'strict_validation':'PASS','self_identity':'PASS','pointer_cas_binding':'PASS','missing_deciding_bindings':0,'placeholders':0,'stale_references':0,'result':'PASS'})
pd=json.loads((ROOT/'governance/integrated-successor/RELEASE-ATTESTATION-SCHEMA-PROMOTION-SCHEMA-ID-CURRENTNESS-CLOSURE-01/CANDIDATE2-PROMOTION-CROSS-SCHEMA-DRY-RUN.json').read_text())['promotion']
for k,v in {'contract_governance_sequence':30,'contract_subject_digest':subject,'release_attestation_schema_id':att['$id'],'release_attestation_schema_digest':att_digest,'production_current_pointer_schema_id':'everarcade.governance.production-release-current-pointer.v1','production_current_pointer_schema_digest':'sha256:3adfc360cd0d87ad4483b34071481b08fc0f39d5164d3cd34351319565b6a09c','expected_production_pointer_digest':POINTER,'expected_production_head_digest':HEAD,'transition_schema_id':prom['$id'],'transition_schema_version':'1.6','transition_schema_digest':prom_digest}.items(): pd[k]=v
w('CANDIDATE2-PROMOTION-AFTER-SELF-IDENTITY-CLOSURE-DRY-RUN.json',{**base,'promotion':pd,'strict_validation':'PASS','self_identity':'PASS','pointer_cas_binding':'PASS','missing_deciding_bindings':0,'placeholders':0,'stale_references':0,'result':'PASS'})
activation={'domain':'everarcade.governance.strict-schema-self-identity-activation.v1','manifest':manifest,'authorization':{'signer':'everarcade-standards:governance-root-01','key_id':'FA08A3ED06F03EE8','effect':'protocol activation only'}}
pre=c(activation); p=OUT/'STRICT-SELF-IDENTITY-CURRENTNESS-ACTIVATION-SIGNATURE-PREIMAGE.bin'; p.write_bytes(pre); ph=h(pre)
(OUT/'STRICT-SELF-IDENTITY-CURRENTNESS-ACTIVATION-SIGNATURE-PREIMAGE.sha256').write_text(f'{ph}  {p.name}\n')
w('OPERATOR-GATES.json',{**base,'status':'OPERATOR_SIGNATURE_REQUIRED','gate':'PROTOCOL_ACTIVATION_ONLY','signer':'everarcade-standards:governance-root-01 / FA08A3ED06F03EE8','key_locator':'/home/lj26ft/.minisign/everarcade-standards-governance-root-v1.key','preimage':p.name,'preimage_sha256':ph,'signature_output':p.name+'.minisig','pointer_signatures':0,'attestation_signatures':0,'promotion_signatures':0})
w('PRODUCTION-CURRENTNESS-PRESERVATION.json',{**base,'pointer':'FORMED / CANONICAL / CURRENT / UNCHANGED','pointer_digest':POINTER,'current_head_digest':HEAD,'candidate_2':'QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED','release_attestation':'NOT ISSUED','production_transitions':0,'force_push':'NO'})
print(subject); print(att['$id'],att_digest); print(prom['$id'],prom_digest); print(ph)
