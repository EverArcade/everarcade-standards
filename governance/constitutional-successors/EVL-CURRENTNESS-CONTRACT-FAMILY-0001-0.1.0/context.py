"""Canonical acceptance context adapter; no caller-supplied authority/currentness flags.
Historical binding checks do not close external A/H acquisition/admission obligations.
"""
import json
from pathlib import Path
import acceptance as a
import verifier as v
from jsonschema import Draft202012Validator

def context(package,digest,repo,commit=None,canonical=False):
 p,plan,pre=a.preflight(package,digest,repo,canonical=canonical)
 if canonical:
  a.check(commit is not None,'ACCEPTANCE_REQUIRED');a.canonical_readback(package,digest,repo,commit)
 elif commit:a.check(pre['fixture_only'],'LOCAL_NONCANONICAL_CONTEXT_DENIED');a.verify_commit(package,digest,repo,commit)
 c=commit or pre['commit'];selection=a.j(p/'instance-selection.json')
 read=lambda path:json.loads(a.obj(repo,c,path))
 cand=read(selection['candidate_path']);prod=read('WORLD-EVR-V1-CURRENT-PRODUCTION-RELEASE.json');cur=read('governance/integrated-successor/release-attestations/CURRENT.json');att=read(cur['immutable_locator']);tup=read(selection['publication_tuple_path'])
 a.check(cand['candidate_id']==cur['candidate_id']==tup['candidate_id']==att['candidate_id']==selection['candidate_id'],'CANDIDATE_BINDING')
 a.check(prod['candidate']==cand['predecessor_production_identity']==att['predecessor_production_identity'],'PREDECESSOR_BINDING')
 a.check(cand['currentness_state']=='CANDIDATE_NOT_CURRENT','ALREADY_CURRENT')
 for field in ['implementation_commit','implementation_tree','formation_transaction_digest']:
  a.check(cand[field]==att[field],'HISTORICAL_'+field)
 a.check(att['candidate_record_digest']==cand['artifact_digest'] and att['candidate_subject_digest']==cand['successor_subject_digest'],'CANDIDATE_RECORD_SUBJECT')
 a.check(cur['attestation_schema_revision']==9 and att['release_attestation_schema_version']=='9','REV9')
 a.check(tup['candidate_store_root']==att['candidate_post_store_root'] and tup['qualification_evidence_seal']==att['qualification_evidence_seal'],'TUPLE_BINDING')
 a.check(tup['implementation_commit']==cand['implementation_commit'] and tup['implementation_tree']==cand['implementation_tree'],'TUPLE_SOURCE')
 # Preserve and validate exact existing signed rev9 subject; do not re-sign it.
 payload=a.obj(repo,c,selection['rev9_payload']);signature=a.obj(repo,c,selection['rev9_payload']+'.minisig');key=a.obj(repo,c,selection['historical_key'])
 unsigned={**att,'signature':''};expected=b'everarcade:production:release-attestation:rev9:v1\0'+a.cb(unsigned)
 a.check(payload==expected,'REV9_SIGNED_SUBJECT');a.check(a.signature(payload,signature,key),'REV9_SIGNATURE')
 a.check(signature.decode()==att['signature'],'REV9_SIGNATURE_RECORD')
 registry=read(a.REG);registration=a.j(p/'registration.json')
 if commit:
  a.check(registry['currentness_contract_registrations']==[registration],'ACTIVE_REGISTRATION')
 else:a.check('currentness_contract_registrations' not in registry,'COMPETING_CONTRACT_REGISTRATION')
 grant=registration['grant'];actor=next(r for r in registry['authorities'] if r['authority_id']==grant['authority_id'])
 a.check(actor['status']=='ACTIVE' and actor['revocation_record'] is None and actor['public_key_id']==grant['key_id'],'PROMOTION_SIGNER_REVOKED')
 schemas=v.schema_set(p);a.check(v.manifest(schemas)==registration['schema_manifest'],'SCHEMA_CONTEXT')
 activation=commit or ('0'*40)  # explicit preview sentinel; never signed/admitted
 previous_event=a.sha(a.cb({'activation_subject':plan['subject'],'activation_commit':activation}))
 inputs={
 'successor_candidate':cand['candidate_id'],'predecessor_candidate':prod['candidate'],'implementation_commit':cand['implementation_commit'],'implementation_tree':cand['implementation_tree'],
 'candidate_record_digest':cand['artifact_digest'],'formation_transaction_digest':cand['formation_transaction_digest'],'candidate_store_transition_digest':att['candidate_store_transition_digest'],'candidate_post_store_root':att['candidate_post_store_root'],'candidate_subject_digest':cand['successor_subject_digest'],'candidate_governance_sequence':cand['governance_sequence'],'candidate_governance_version':cand['governance_version'],
 'qualification_evidence_digest':att['qualification_evidence_seal'],'r20_digest':att['r20_evidence_seal'],'release_attestation_digest':cur['attestation_digest'],'release_attestation_schema_digest':cur['attestation_schema_digest'],'release_attestation_schema_id':cur['attestation_schema_id'],'release_attestation_revision':cur['attestation_schema_revision'],
 'publication_tuple_digest':att['canonical_publication_tuple_digest'],'publication_tuple_contract_id':att['canonical_publication_tuple_contract_id'],'publication_reference_model_id':att['publication_reference_model_id'],'publication_reference_type':tup['publication_reference']['reference_type'],'publication_reference':tup['publication_reference']['identity'],'canonical_source':tup['canonical_source'],
 'predecessor_pointer_digest':prod['production_pointer'],'predecessor_head_digest':prod['current_head'],'contract_manifest_digest':registration['family_sha256'],'activation_commit':activation,'order':1,'previous_event':previous_event}
 # First family event only. Future successor/retry contexts require a new bound
 # acceptance/event receipt; unknown event histories fail closed, never guess order.
 a.check(registration['initial_promotion_order']==1 and registration['order_domain']=='constitutional-git-ancestry/currentness-family-v1','ORDER_DOMAIN')
 records=v.derive(inputs,schemas)
 for kind,record in records.items():Draft202012Validator(schemas[kind]).validate(record)
 fresh={'head_count':1,'pointer':prod['production_pointer'],'head':prod['current_head'],'candidate':prod['candidate'],'registry_digest':a.sha(a.obj(repo,c,a.REG)),'activation_commit':activation,'next_order':1,'previous_event':previous_event}
 ctx={'expected_inputs':inputs,'next_order':1,'previous_event':previous_event,'schema_manifest':v.manifest(schemas),'derivation_graph':v.EDGES,'actor':grant['authority_id'],'authority_status':'ACTIVE','grant_scope':grant['scope'],'onward_delegation':grant['onward_delegation'],'grant_digest':a.sha(a.cb(grant)),'registry_digest':fresh['registry_digest'],'activation_commit':activation,'contract_manifest_digest':registration['family_sha256'],'forbidden_effects':[],'expected_prestate':fresh,'public_key':a.obj(repo,c,grant['key_path'])}
 return {'canonical_effective':canonical,'preview_only':commit is None,'fixture_only':pre['fixture_only'],'governance_context':ctx,'derived_unsigned_records':records,'schema_manifest':v.manifest(schemas),'production':prod,'candidate':cand,'P_dependencies':['A independently obtainable exact checksum/distribution/public evidence','H exact promotion-deciding admission obligations','P full qualification/authority/currentness revalidation'],'promotion_admission':False,'production_writes':0}

if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--package',required=True);ap.add_argument('--digest',required=True);ap.add_argument('--repo',required=True);ap.add_argument('--commit');args=ap.parse_args()
 result=context(args.package,args.digest,args.repo,args.commit,canonical=bool(args.commit));result['governance_context']['public_key']=result['governance_context']['public_key'].decode();print(json.dumps(result))
