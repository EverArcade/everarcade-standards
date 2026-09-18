"""Prospective governance-only ancestry repair. Never signs or promotes."""
import argparse, copy, hashlib, json, os, pathlib, subprocess, tempfile
PARENT='6381549172dfe939897bf35d2770678966a9e0f0'
PARENT_TREE='ec612c1668866df30cb857a64aebffc579b595b5'
OLD_PARENT='02d82546302087df9236de0bdc8a0cd88393117d'
URL='https://github.com/lj26ft/everarcade-standards.git'
OLD_REF='refs/heads/governance/currentness-contract-family-0001'
REF='refs/heads/governance/currentness-family-ancestry-domain-0001'
OLD='governance/constitutional-successors/EVL-CURRENTNESS-CONTRACT-FAMILY-0001-0.1.0'
DEST='governance/constitutional-successors/EVL-CURRENTNESS-FAMILY-ANCESTRY-DOMAIN-0001-0.1.0'
REG='governance/registry/authorities.json'
CONST='governance/constitution/constitution-record.json'
DOMAIN='constitutional-git-ancestry/currentness-family-v1'
ERRONEOUS='canonical-git-ancestry/currentness-family-v1'
def check(ok,why):
 if not ok:raise ValueError(why)
def cb(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode('ascii')
def sha(b):return 'sha256:'+hashlib.sha256(b).hexdigest()
def j(p):return json.loads(pathlib.Path(p).read_bytes())
def call(*args,**kw):
 p=subprocess.run(list(map(str,args)),capture_output=True,**kw)
 check(p.returncode==0,'COMMAND:'+str(args[0])+':'+p.stderr.decode(errors='replace')[:250]);return p.stdout
def obj(repo,c,path):return call('git','-C',repo,'show',c+':'+path)
def read(repo,c,path):return json.loads(obj(repo,c,path))
def refs():return {l.split()[1]:l.split()[0] for l in call('git','ls-remote',URL).decode().splitlines()}
def signature(payload,sig,key):
 with tempfile.TemporaryDirectory() as td:
  td=pathlib.Path(td)
  for name,b in [('payload',payload),('sig',sig),('key',key)]:(td/name).write_bytes(b)
  return subprocess.run(['minisign','-V','-q','-m',str(td/'payload'),'-x',str(td/'sig'),'-p',str(td/'key')],capture_output=True).returncode==0
def validate_resolution(r):
 check(set(r)=={'schema','predecessor','predecessor_ref','selected_domain','replaced_family_literal','mode','aliases','mapping_edges','historical_reinterpretation','order_semantics','production_effects','waived_dependencies','unknown_defaulting'},'UNKNOWN_RESOLUTION_FIELD')
 check(r['schema']=='everarcade.currentness.ancestry-resolution.v1','RESOLUTION_SCHEMA')
 check(r['predecessor']==PARENT and r['predecessor_ref']==OLD_REF,'STALE_PREDECESSOR')
 check(r['selected_domain']==DOMAIN,'WRONG_DOMAIN')
 check(r['replaced_family_literal']==ERRONEOUS,'WRONG_DEFECT')
 check(r['mode']=='PROSPECTIVE_REPLACEMENT_NOT_HISTORICAL_EQUIVALENCE','FORGED_EQUIVALENCE')
 check(r['aliases']==[] and r['mapping_edges']==[],'MAPPING_OR_CYCLE')
 check(r['historical_reinterpretation'] is False,'BACKDATING')
 check(r['order_semantics']=={
  'ancestry':'Git commit ancestry in the pinned canonical repository; timestamps do not establish authority',
  'activation':'exact sole-parent repair successor of pinned G02; both preexisting role signatures; complete exact tree; create-only ref; independent readback',
  'first_promotion_order':1,
  'first_previous_event':'sha256(compact-sorted-ASCII-JSON-plus-LF({activation_subject:repair_subject,activation_commit:repair_commit}))',
  'later_events':'No later-event adapter or order bridge introduced; separate governed M event adapter required',
  'historical_sequence':'Preserved as a subject binding only; never arithmetic continuation of 30/47/48',
  'non_equivalence':'No claim about equality, subset or superset between previously named semantic domains',
  'scope':'One accepted currentness-family event lineage rooted in the repair activation; no acceptance of arbitrary Git ancestors as authorized events'},'ANCESTRY_SEMANTICS_CHANGED')
 check(r['production_effects']==0 and r['waived_dependencies']==[] and r['unknown_defaulting'] is False,'BUNDLED_PROMOTION_OR_WAIVER')
def load(package,digest):
 p=pathlib.Path(package);check(sha((p/'PACKAGE-MANIFEST.json').read_bytes())==digest,'PACKAGE_DIGEST')
 m=j(p/'PACKAGE-MANIFEST.json')
 for name,d in m['files'].items():
  q=p/name;check(not pathlib.Path(name).is_absolute() and '..' not in pathlib.Path(name).parts and not q.is_symlink(),'UNSAFE_MEMBER')
  check(sha(q.read_bytes())==d,'MEMBER_DRIFT:'+name)
 plan=j(p/'activation.json');core=plan['core'];validate_resolution(j(p/'resolution.json'))
 check(core['parent']==PARENT and core['parent_tree']==PARENT_TREE and core['target_ref']==REF,'PREDECESSOR_OR_TARGET')
 check(core['subject']==sha(b'everarcade:governance:ancestry-repair-subject:v1\0'+cb({k:v for k,v in core.items() if k!='subject'})),'SUBJECT')
 check(core['production_effects']==0 and core['first_promotion_order']==1,'ORDER_OR_EFFECT')
 check(core['canonical_refs'][OLD_REF]==PARENT and REF not in core['canonical_refs'],'FROZEN_REFS')
 for path,x in core['content_writes'].items():
  check(path in [REG,CONST] or path.startswith(DEST+'/'),'PROTECTED_WRITE')
  check(sha((p/x['member']).read_bytes())==x['sha256'],'CONTENT_DRIFT')
 for role in ['root','authority']:
  b=(p/(role+'-payload.bin')).read_bytes();payload=json.loads(b)
  expected={'domain':'everarcade:governance:ancestry-repair-acceptance:v1:'+role,'decision':'ACCEPT_PROSPECTIVE_RESOLUTION','role':role,'signer':core['signers'][role],'activation_sha256':sha((p/'activation.json').read_bytes()),'subject':core['subject'],'parent':PARENT,'target_ref':REF,'production_effects':0}
  check(b==cb(expected),'ROLE_PAYLOAD')
 return p,plan
def verify_parent(package,digest,repo):
 p,plan=load(package,digest);proof=j(p/'predecessor-proof.json')
 check(call('git','-C',repo,'rev-parse',PARENT+'^{tree}').decode().strip()==PARENT_TREE,'G02_TREE')
 check(call('git','-C',repo,'show','-s','--format=%P',PARENT).decode().strip()==OLD_PARENT,'G02_PARENT')
 paths=call('git','-C',repo,'diff-tree','--no-commit-id','--name-only','-r',OLD_PARENT,PARENT).decode().splitlines()
 check(len(paths)==25 and set(paths)==set(proof['G02_writes']),'G02_WRITE_SET')
 for path,d in proof['G02_writes'].items():check(sha(obj(repo,PARENT,path))==d,'G02_BYTES')
 for path,d in proof['protected_bindings'].items():check(sha(obj(repo,PARENT,path))==d,'PROTECTED_PRESTATE')
 oldreg=read(repo,PARENT,REG);newreg=j(p/'registry.json')
 for role,required in [('root',['constitutional_amendment','registry_change']),('authority',['standards_accept','ordinary_lifecycle_within_scope'])]:
  signer=plan['core']['signers'][role];rows=[r for r in oldreg['authorities'] if r['authority_id']==signer['authority_id']]
  check(len(rows)==1,'AUTHORITY_ID');row=rows[0]
  check(row['status']=='ACTIVE' and row['revocation_record'] is None and set(required)<=set(row['powers']),'AUTHORITY_SCOPE')
  check(row['public_key_id']==signer['key_id'] and row['actor_id']==signer['actor_id'],'SIGNER_BINDING')
  key=obj(repo,PARENT,signer['key_path']);check(sha(key)==signer['public_key_sha256'] and key==(p/(role+'.pub')).read_bytes(),'KEY_BINDING')
  check(signature(obj(repo,PARENT,OLD+'/'+role+'-payload.bin'),obj(repo,PARENT,OLD+'/'+role+'.minisig'),key),'G02_SIGNATURE')
 check(oldreg['authorities']==newreg['authorities'],'AUTHORITY_EXPANSION')
 check({k:v for k,v in oldreg.items() if k not in ['registry_id','currentness_contract_registrations','predecessor_registry']}=={k:v for k,v in newreg.items() if k not in ['registry_id','currentness_contract_registrations','predecessor_registry']},'UNRELATED_REGISTRY_DELTA')
 check(newreg['predecessor_registry']=={'commit':PARENT,'preserved_copy':DEST+'/previous-registry.json','sha256':sha(obj(repo,PARENT,REG))},'REGISTRY_PREDECESSOR')
 old=data_old=read(repo,PARENT,OLD+'/registration.json');new=j(p/'registration.json')
 check(newreg['currentness_contract_registrations']==[new],'REGISTRATION')
 check(new['grant']==old['grant'],'PROMOTION_POWER_DELTA')
 check(new['schema_manifest']==old['schema_manifest'],'SCHEMA_DELTA')
 check(new['order_domain']==DOMAIN and new['initial_promotion_order']==1,'ORDER')
 oldfamily=read(repo,PARENT,OLD+'/family.json');family=j(p/'family.json')
 expected=copy.deepcopy(oldfamily);expected['contracts']['order']['domain']=DOMAIN
 expected['contracts']['order']['activation_parent']=PARENT
 expected['integration']['acceptance.py']=sha((p/'acceptance.py').read_bytes())
 expected['integration']['context.py']=sha((p/'context.py').read_bytes())
 check(family==expected,'UNRELATED_FAMILY_DELTA')
 check(new['family_sha256']==sha((p/'family.json').read_bytes()),'FAMILY_BINDING')
 check(j(p/'constitution.json')['order_domain']==family['contracts']['order']['domain']==new['order_domain'],'CONTEXT_AMBIGUITY')
 check(family['contracts']['order']['activation_parent']==new['parent_commit']==PARENT,'ACTIVATION_PARENT_BINDING')
 for kind,d in new['schema_manifest'].items():check(sha(obj(repo,PARENT,OLD+'/schemas/'+kind+'.json'))==d,'SCHEMA_BINDING')
 check(j(p/'power-delta.json')['new_promotion_actions']==[],'POWER_DELTA')
 verify_baseline(p,repo)
 return p,plan
def verify_baseline(p,repo):
 selection=read(repo,PARENT,OLD+'/instance-selection.json');cand=read(repo,PARENT,selection['candidate_path']);prod=read(repo,PARENT,'WORLD-EVR-V1-CURRENT-PRODUCTION-RELEASE.json')
 cur=read(repo,PARENT,'governance/integrated-successor/release-attestations/CURRENT.json');att=read(repo,PARENT,cur['immutable_locator']);tup=read(repo,PARENT,selection['publication_tuple_path']);reg=read(repo,PARENT,OLD+'/registration.json')
 baseline=j(p/'G02-context.json');ctx=baseline['governance_context'];oldsubject=read(repo,PARENT,OLD+'/root-payload.bin')['subject']
 check(cand['candidate_id']==cur['candidate_id']==att['candidate_id']==tup['candidate_id'],'HISTORICAL_CANDIDATE')
 check(prod['candidate']==cand['predecessor_production_identity']==att['predecessor_production_identity'],'HISTORICAL_PREDECESSOR')
 expected={
 'successor_candidate':cand['candidate_id'],'predecessor_candidate':prod['candidate'],'implementation_commit':cand['implementation_commit'],'implementation_tree':cand['implementation_tree'],
 'candidate_record_digest':cand['artifact_digest'],'formation_transaction_digest':cand['formation_transaction_digest'],'candidate_store_transition_digest':att['candidate_store_transition_digest'],'candidate_post_store_root':att['candidate_post_store_root'],'candidate_subject_digest':cand['successor_subject_digest'],'candidate_governance_sequence':cand['governance_sequence'],'candidate_governance_version':cand['governance_version'],
 'qualification_evidence_digest':att['qualification_evidence_seal'],'r20_digest':att['r20_evidence_seal'],'release_attestation_digest':cur['attestation_digest'],'release_attestation_schema_digest':cur['attestation_schema_digest'],'release_attestation_schema_id':cur['attestation_schema_id'],'release_attestation_revision':cur['attestation_schema_revision'],
 'publication_tuple_digest':att['canonical_publication_tuple_digest'],'publication_tuple_contract_id':att['canonical_publication_tuple_contract_id'],'publication_reference_model_id':att['publication_reference_model_id'],'publication_reference_type':tup['publication_reference']['reference_type'],'publication_reference':tup['publication_reference']['identity'],'canonical_source':tup['canonical_source'],
 'predecessor_pointer_digest':prod['production_pointer'],'predecessor_head_digest':prod['current_head'],'contract_manifest_digest':reg['family_sha256'],'activation_commit':PARENT,'order':1,'previous_event':sha(cb({'activation_subject':oldsubject,'activation_commit':PARENT}))}
 check(ctx['expected_inputs']==expected and baseline['production']==prod and baseline['candidate']==cand,'BASELINE_CONTEXT')
 for key in ['implementation_commit','implementation_tree','formation_transaction_digest']:check(cand[key]==att[key],'REV9_BINDING')
 check(cur['attestation_schema_revision']==9 and att['release_attestation_schema_version']=='9','REV9_REVISION')
 unsigned={**att,'signature':''};payload=obj(repo,PARENT,selection['rev9_payload']);sig=obj(repo,PARENT,selection['rev9_payload']+'.minisig')
 check(payload==b'everarcade:production:release-attestation:rev9:v1\0'+cb(unsigned),'REV9_PAYLOAD')
 check(signature(payload,sig,obj(repo,PARENT,selection['historical_key'])) and sig.decode()==att['signature'],'REV9_SIGNATURE')
 check(ctx['grant_digest']==sha(cb(reg['grant'])) and ctx['schema_manifest']==reg['schema_manifest'],'BASELINE_GRANT_SCHEMA')
 check(ctx['public_key'].encode()==obj(repo,PARENT,reg['grant']['key_path']),'BASELINE_PUBLIC_KEY')
def remote_guard(plan,expected=None):
 rs=refs();baseline=plan['core']['canonical_refs'];target=rs.pop(REF,None)
 check(rs==baseline,'SOURCE_STATE_DRIFT');check(target in [None,expected] if expected else target is None,'TARGET_CONFLICT')
 return target
def fixed_writes(p,plan):
 w={path:(p/x['member']).read_bytes() for path,x in plan['core']['content_writes'].items()}
 for name in ['activation.json','root-payload.bin','authority-payload.bin']:w[DEST+'/'+name]=(p/name).read_bytes()
 return w
def complete_writes(p,plan,root,authority,check_signatures=True):
 sigs={'root':root,'authority':authority}
 if check_signatures:
  for role,b in sigs.items():check(signature((p/(role+'-payload.bin')).read_bytes(),b,(p/(role+'.pub')).read_bytes()),'INVALID_'+role.upper()+'_SIGNATURE')
 w=fixed_writes(p,plan)
 receipt={'schema':'everarcade.currentness.ancestry-repair-receipt.v1','subject':plan['core']['subject'],'parent':PARENT,'target_ref':REF,'fixed_writes':{k:sha(v) for k,v in w.items()},'signatures':{k:sha(v) for k,v in sigs.items()},'production_effects':0}
 for role,b in sigs.items():w[DEST+'/'+role+'.minisig']=b
 w[DEST+'/receipt.json']=cb(receipt);return w
def tree(repo,w):
 with tempfile.TemporaryDirectory() as td:
  env={**os.environ,'GIT_INDEX_FILE':str(pathlib.Path(td)/'index')};call('git','-C',repo,'read-tree',PARENT,env=env)
  for path,b in sorted(w.items()):
   oid=call('git','-C',repo,'hash-object','-w','--stdin',input=b).decode().strip();call('git','-C',repo,'update-index','--add','--cacheinfo','100644',oid,path,env=env)
  return call('git','-C',repo,'write-tree',env=env).decode().strip()
def commit(repo,t,metadata):
 env={**os.environ,'GIT_AUTHOR_NAME':metadata['name'],'GIT_COMMITTER_NAME':metadata['name'],'GIT_AUTHOR_EMAIL':metadata['email'],'GIT_COMMITTER_EMAIL':metadata['email'],'GIT_AUTHOR_DATE':metadata['date'],'GIT_COMMITTER_DATE':metadata['date']}
 return call('git','-C',repo,'-c','commit.gpgSign=false','commit-tree',t,'-p',PARENT,input=metadata['message'].encode(),env=env).decode().strip()
def verify_structure(p,plan,repo,c,w):
 check(call('git','-C',repo,'show','-s','--format=%P',c).decode().strip()==PARENT,'SOLE_PARENT')
 changed=call('git','-C',repo,'diff-tree','--no-commit-id','--name-only','-r',PARENT,c).decode().splitlines();check(set(changed)==set(w),'EXACT_WRITE_SET')
 for path,b in w.items():
  check(path in [REG,CONST] or path.startswith(DEST+'/'),'PROTECTED_WRITE')
  check(obj(repo,c,path)==b,'WRITE_BYTES');check(call('git','-C',repo,'ls-tree',c,'--',path).decode().split()[:2]==['100644','blob'],'MODE')
 t=tree(repo,w);check(call('git','-C',repo,'rev-parse',c+'^{tree}').decode().strip()==t,'TREE')
 check(commit(repo,t,plan['metadata'])==c,'COMMIT_BYTES');return t
def verify_commit(package,digest,repo,c):
 p,plan=verify_parent(package,digest,repo)
 w=complete_writes(p,plan,obj(repo,c,DEST+'/root.minisig'),obj(repo,c,DEST+'/authority.minisig'))
 t=verify_structure(p,plan,repo,c,w)
 return {'commit':c,'tree':t,'subject':plan['core']['subject'],'signed':True,'canonical_effective':False,'production_effects':0,'write_count':len(w)}
def materialize(package,digest,repo,root,authority):
 p,plan=verify_parent(package,digest,repo);remote_guard(plan)
 w=complete_writes(p,plan,pathlib.Path(root).read_bytes(),pathlib.Path(authority).read_bytes())
 c=commit(repo,tree(repo,w),plan['metadata']);result=verify_commit(package,digest,repo,c);remote_guard(plan);return result
def readback(package,digest,repo,c):
 p,plan=verify_parent(package,digest,repo);check(remote_guard(plan,c)==c,'NOT_PUBLISHED')
 with tempfile.TemporaryDirectory() as td:
  fresh=pathlib.Path(td)/'fresh.git';call('git','init','--bare',fresh);call('git','-C',fresh,'fetch','--no-tags',URL,REF)
  check(call('git','-C',fresh,'rev-parse','FETCH_HEAD').decode().strip()==c,'REF_MISMATCH')
  out=verify_commit(package,digest,fresh,c)
 check(remote_guard(plan,c)==c,'READBACK_DRIFT');out['canonical_effective']=True;return out
def publish(package,digest,repo,c):
 p,plan=verify_parent(package,digest,repo);verify_commit(package,digest,repo,c)
 if remote_guard(plan,c)!=c:
  call('git','-C',repo,'-c','push.followTags=false','push','--atomic','--porcelain','--force-with-lease='+REF+':',URL,c+':'+REF)
 return readback(package,digest,repo,c)
def derive_context(package,digest,repo,c):
 # Pure derivation. Public context CLI additionally requires real signatures and canonical readback.
 p,plan=verify_parent(package,digest,repo);family=read(repo,c,DEST+'/family.json');reg=read(repo,c,DEST+'/registration.json');constitution=read(repo,c,CONST)
 validate_resolution(read(repo,c,DEST+'/resolution.json'))
 check(family['contracts']['order']['domain']==reg['order_domain']==constitution['order_domain']==DOMAIN,'CONTEXT_AMBIGUITY')
 check(read(repo,c,REG)['currentness_contract_registrations']==[reg],'REGISTRY_CONTEXT')
 proof=j(p/'predecessor-proof.json')
 for path,d in proof['protected_bindings'].items():check(sha(obj(repo,c,path))==d,'PROTECTED_STATE_CHANGED')
 # Context is a deterministic transformation of independently frozen G02 context,
 # whose complete read dependencies are pinned above, not caller authority/currentness flags.
 baseline=j(p/'G02-context.json');ctx=baseline['governance_context'];inputs=ctx['expected_inputs']
 inputs['activation_commit']=c;inputs['contract_manifest_digest']=reg['family_sha256']
 inputs['previous_event']=sha(cb({'activation_subject':plan['core']['subject'],'activation_commit':c}));inputs['order']=1
 ctx.update({'activation_commit':c,'contract_manifest_digest':reg['family_sha256'],'registry_digest':sha(obj(repo,c,REG)),'previous_event':inputs['previous_event'],'next_order':1})
 ctx['expected_prestate'].update({'activation_commit':c,'registry_digest':ctx['registry_digest'],'previous_event':inputs['previous_event'],'next_order':1})
 check(ctx['grant_digest']==sha(cb(reg['grant'])),'GRANT_CHANGED')
 prod=read(repo,c,'WORLD-EVR-V1-CURRENT-PRODUCTION-RELEASE.json');selection=read(repo,PARENT,OLD+'/instance-selection.json');candidate=read(repo,c,selection['candidate_path'])
 check(prod==baseline['production'] and candidate==baseline['candidate'],'CURRENTNESS_DRIFT')
 check('50f465fd' in prod['candidate'] and candidate['currentness_state']=='CANDIDATE_NOT_CURRENT','PRODUCTION_BOUNDARY')
 return {'order_domain':DOMAIN,'governance_context':ctx,'production':prod,'candidate':candidate,'canonical_effective':False,'promotion_admission':False,'production_effects':0,'context_source':'verified G02 read dependencies plus exact prospective repair transformation','H_partition':{'promotion_deciding':17,'unknown':95,'waived':0},'P_constructed':False}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['verify','materialize','verify-commit','publish','readback','context']);ap.add_argument('--package',required=True);ap.add_argument('--digest',required=True);ap.add_argument('--repo',required=True);ap.add_argument('--commit');ap.add_argument('--root-signature');ap.add_argument('--authority-signature');args=ap.parse_args()
 if args.mode=='verify':
  p,plan=verify_parent(args.package,args.digest,args.repo);remote_guard(plan);out={'signable':True,'signed':False,'executed':False}
 elif args.mode=='materialize':
  check(args.root_signature and args.authority_signature,'EXTERNAL_SIGNATURES_REQUIRED');out=materialize(args.package,args.digest,args.repo,args.root_signature,args.authority_signature)
 elif args.mode=='context':
  check(args.commit,'COMMIT_REQUIRED');readback(args.package,args.digest,args.repo,args.commit);out=derive_context(args.package,args.digest,args.repo,args.commit);out['canonical_effective']=True
 else:
  check(args.commit,'COMMIT_REQUIRED');out={'verify-commit':verify_commit,'publish':publish,'readback':readback}[args.mode](args.package,args.digest,args.repo,args.commit)
 print(json.dumps(out))
if __name__=='__main__':main()
