"""Exact governance-only transaction. Never signs or promotes.
Public CLI has no fixture-key option. Fixture execution uses a separately built
package/registry in isolated local repositories and never claims canonical effect.
"""
from pathlib import Path
import json,hashlib,subprocess,tempfile,os,argparse
import verifier as v
URL='https://github.com/lj26ft/everarcade-standards.git'
PIN='02d82546302087df9236de0bdc8a0cd88393117d'
D='governance/constitutional-successors/EVL-CURRENTNESS-CONTRACT-FAMILY-0001-0.1.0'
REF='refs/heads/governance/currentness-contract-family-0001'
REG='governance/registry/authorities.json';CONST='governance/constitution/constitution-record.json'
def cb(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode()
def sha(b):return 'sha256:'+hashlib.sha256(b).hexdigest()
def check(ok,why):
 if not ok:raise ValueError(why)
def call(*a,**kw):
 p=subprocess.run(list(map(str,a)),capture_output=True,**kw)
 if p.returncode:raise ValueError('COMMAND:'+str(a[0])+':'+p.stderr.decode(errors='replace')[:200])
 return p.stdout
def obj(repo,c,path):return call('git','-C',repo,'show',c+':'+path)
def j(p):return json.loads(Path(p).read_bytes())
def refs(origin):return {x.split()[1]:x.split()[0] for x in call('git','ls-remote',origin).decode().splitlines()}
def signature(message,sig,key):return v.signature_ok(message,sig.decode('ascii'),key)
def load(package,digest):
 p=Path(package);raw=(p/'PACKAGE-MANIFEST.json').read_bytes();check(sha(raw)==digest,'PACKAGE_DIGEST')
 m=json.loads(raw)
 for n,d in m['files'].items():
  q=p/n;check(not Path(n).is_absolute() and '..' not in Path(n).parts and not q.is_symlink(),'UNSAFE_PATH');check(sha(q.read_bytes())==d,'MEMBER_DRIFT:'+n)
 plan=j(p/'transaction.json');pre=j(p/'prestate.json');registration=j(p/'registration.json')
 check(plan['target_ref']==REF and plan['parent']==pre['commit'],'TARGET_OR_PARENT')
 check(plan['order_domain']=='constitutional-git-ancestry/currentness-family-v1' and plan['registration_order']==1,'ORDER')
 check(plan['production_mutations']==plan['Q1_mutations']==plan['reviewer_mutations']==0,'BUNDLED_EFFECT')
 check(plan['fixed_writes'] and set(plan['signature_writes'])=={D+'/root.minisig',D+'/authority.minisig',D+'/receipt.json'},'SIGNATURE_WRITES')
 check(all(n in [REG,CONST] or n.startswith(D+'/') for n in plan['fixed_writes']),'BUNDLED_WRITE')
 check(set(plan['fixed_writes']).isdisjoint(plan['signature_writes']),'OVERLAPPING_WRITES')
 for n,d in plan['fixed_writes'].items():check(sha((p/d['member']).read_bytes())==d['sha256'],'FIXED_BYTES')
 schema=v.schema_set(p);check(v.manifest(schema)==registration['schema_manifest'],'SCHEMA_REGISTRY');v.acyclic(j(p/'derivation-graph.json'))
 for s in schema.values():v.Draft202012Validator.check_schema(s)
 check(registration['grant']['onward_delegation'] is False and registration['grant']['scope']=='production-currentness-transition-only','GRANT_SCOPE')
 for role in ['root','authority']:
  payload=j(p/(role+'-payload.bin'))
  check(cb(payload)==(p/(role+'-payload.bin')).read_bytes(),'PAYLOAD_SERIALIZATION')
  check(payload['domain']=='everarcade:governance:currentness-family-acceptance:v1:'+role,'SIGNATURE_DOMAIN')
  check(payload['transaction_core_sha256']==sha(cb(plan['core'])) and payload['prestate_sha256']==sha((p/'prestate.json').read_bytes()),'PAYLOAD_PRESTATE')
  check(payload['role']==role and payload['signer']==plan['signers'][role],'WRONG_SIGNER_BINDING')
  check(payload['subject']==plan['subject'] and payload['nonce']==plan['nonce'],'WRONG_SUBJECT')
 check(plan['subject']==sha(b'everarcade:governance:currentness-family-subject:v1\0'+cb(plan['core'])),'SUBJECT')
 check(plan['nonce']==sha(b'everarcade:governance:currentness-family-nonce:v1\0'+cb({'subject':plan['subject'],'parent':pre['commit'],'target_ref':REF})),'NONCE')
 check(plan['core']['commit_metadata']==plan['commit_metadata'] and plan['core']['parent']==pre['commit'] and plan['core']['target_ref']==REF,'CORE_CONTEXT')
 check(plan['core']['registration_sha256']==sha((p/'registration.json').read_bytes()),'REGISTRATION_BINDING')
 check(plan['core']['content_writes']=={k:d for k,d in plan['fixed_writes'].items() if k not in [D+'/root-payload.bin',D+'/authority-payload.bin']},'CONTENT_PLAN_BINDING')
 return p,plan,pre

def preflight(package,digest,repo,canonical=False):
 p,plan,pre=load(package,digest)
 check(call('git','-C',repo,'rev-parse',pre['commit']+'^{tree}').decode().strip()==pre['tree'],'PRESTATE_TREE')
 for path,d in pre['bindings'].items():check(sha(obj(repo,pre['commit'],path))==d,'PRESTATE_BYTES:'+path)
 old=json.loads(obj(repo,pre['commit'],REG));new=j(p/'registry.json')
 for k,val in old.items():
  if k!='registry_id':check(new.get(k)==val,'OLD_REGISTRY_MUTATED:'+k)
 check(set(new)-set(old)=={'currentness_contract_registrations'},'REGISTRY_EXPANSION')
 check(len(new['currentness_contract_registrations'])==1,'DUPLICATE_REGISTRATION')
 for role in ['root','authority']:
  signer=plan['signers'][role];rows=[r for r in old['authorities'] if r['authority_id']==signer['authority_id']];check(len(rows)==1,'SIGNER_REGISTRY')
  row=rows[0];needed=['constitutional_amendment','registry_change','authority_scope_delegation'] if role=='root' else ['standards_accept']
  check(row['status']=='ACTIVE' and row['revocation_record'] is None and all(x in row['powers'] for x in needed),'REVOKED_OR_UNSCOPED_SIGNER')
  check(row['public_key_id']==signer['key_id'],'KEY_ID')
  key=obj(repo,pre['commit'],signer['key_path']);check(key==(p/(role+'.pub')).read_bytes() and sha(key)==signer['public_key_sha256'],'KEY_BINDING')
 if canonical:
  check(pre['commit']==PIN and pre['origin']==URL and not pre['fixture_only'],'NOT_CANONICAL_PACKAGE')
 return p,plan,pre

def remote_check(pre,expected=None,origin=None):
 rs=refs(origin or pre['origin']);baseline=pre['canonical_refs'];target=rs.get(REF)
 check({k:v for k,v in rs.items() if k!=REF}==baseline,'REMOTE_PRESTATE_DRIFT')
 check(target in [None,expected] if expected else target is None,'COMPETING_HEAD')
 return target

def writes(package,digest,repo,root_sig,authority_sig):
 p,plan,pre=preflight(package,digest,repo)
 sigs={'root':Path(root_sig).read_bytes(),'authority':Path(authority_sig).read_bytes()}
 for role,b in sigs.items():check(signature((p/(role+'-payload.bin')).read_bytes(),b,(p/(role+'.pub')).read_bytes()),'INVALID_'+role.upper()+'_SIGNATURE')
 w={k:(p/d['member']).read_bytes() for k,d in plan['fixed_writes'].items()}
 for role,b in sigs.items():w[D+'/'+role+'.minisig']=b
 receipt={'schema':'everarcade.currentness-family-acceptance-receipt.v1','subject':plan['subject'],'parent':pre['commit'],'target_ref':REF,'payloads':{r:sha((p/(r+'-payload.bin')).read_bytes()) for r in sigs},'signatures':{r:sha(b) for r,b in sigs.items()},'fixed_writes':{k:sha(b) for k,b in w.items() if not k.endswith('.minisig')},'production_effects':0}
 w[D+'/receipt.json']=cb(receipt);return w

def tree(repo,parent,writes):
 with tempfile.TemporaryDirectory() as td:
  env={**os.environ,'GIT_INDEX_FILE':str(Path(td)/'index')};call('git','-C',repo,'read-tree',parent,env=env)
  for path,b in sorted(writes.items()):
   check(not path.startswith('/') and '..' not in Path(path).parts,'UNSAFE_WRITE')
   oid=call('git','-C',repo,'hash-object','-w','--stdin',input=b).decode().strip();call('git','-C',repo,'update-index','--add','--cacheinfo','100644',oid,path,env=env)
  return call('git','-C',repo,'write-tree',env=env).decode().strip()

def commit(repo,parent,tree_id,metadata):
 env={**os.environ,'GIT_AUTHOR_NAME':metadata['name'],'GIT_AUTHOR_EMAIL':metadata['email'],'GIT_COMMITTER_NAME':metadata['name'],'GIT_COMMITTER_EMAIL':metadata['email'],'GIT_AUTHOR_DATE':metadata['date'],'GIT_COMMITTER_DATE':metadata['date']}
 return call('git','-C',repo,'-c','commit.gpgSign=false','commit-tree',tree_id,'-p',parent,input=metadata['message'].encode(),env=env).decode().strip()

def verify_commit(package,digest,repo,c):
 p,plan,pre=preflight(package,digest,repo)
 check(call('git','-C',repo,'show','-s','--format=%P',c).decode().strip()==pre['commit'],'SOLE_PARENT')
 with tempfile.TemporaryDirectory() as td:
  td=Path(td)
  for role in ['root','authority']:(td/role).write_bytes(obj(repo,c,D+'/'+role+'.minisig'))
  w=writes(package,digest,repo,td/'root',td/'authority')
 changed=set(call('git','-C',repo,'diff-tree','--no-commit-id','--name-only','-r',pre['commit'],c).decode().splitlines());check(changed==set(w),'PARTIAL_OR_BUNDLED_WRITE')
 for path,b in w.items():
  check(obj(repo,c,path)==b,'ALTERED_WRITE:'+path);check(call('git','-C',repo,'ls-tree',c,'--',path).decode().split()[:2]==['100644','blob'],'FILE_MODE')
 expected_tree=tree(repo,pre['commit'],w);check(call('git','-C',repo,'rev-parse',c+'^{tree}').decode().strip()==expected_tree,'TREE')
 check(commit(repo,pre['commit'],expected_tree,plan['commit_metadata'])==c,'COMMIT_METADATA')
 return {'signed':True,'commit':c,'tree':expected_tree,'subject':plan['subject'],'production_effects':0,'canonical_effective':False}

def materialize(package,digest,repo,root_sig,authority_sig):
 p,plan,pre=preflight(package,digest,repo);w=writes(package,digest,repo,root_sig,authority_sig);t=tree(repo,pre['commit'],w);c=commit(repo,pre['commit'],t,plan['commit_metadata']);return verify_commit(package,digest,repo,c)

def local_publish(package,digest,repo,c,guard_refs,failpoint=None):
 """Atomic receiver-side model. No network, refuses non-fixture packages."""
 p,plan,pre=preflight(package,digest,repo);check(pre['fixture_only'],'LOCAL_FIXTURE_ONLY');verify_commit(package,digest,repo,c)
 current=call('git','-C',repo,'for-each-ref','--format=%(refname) %(objectname)').decode();rs=dict(l.split() for l in current.splitlines())
 if rs.get(REF)==c:
  check({k:v for k,v in rs.items() if k!=REF}==guard_refs,'RETRY_PRESTATE');return 'IDEMPOTENT_READBACK'
 check(rs==guard_refs,'LOCAL_PRESTATE_DRIFT')
 if failpoint=='before':raise ValueError('INJECTED_BEFORE_COMMIT')
 commands=['start']+['verify '+ref+' '+oid for ref,oid in sorted(guard_refs.items())]+['create '+REF+' '+c,'prepare']
 if failpoint=='prepared':commands+=['abort']
 else:commands+=['commit']
 call('git','-C',repo,'update-ref','--stdin',input=('\n'.join(commands)+'\n').encode())
 if failpoint in ['prepared','after']:raise ValueError('INJECTED_'+failpoint.upper())
 verify_commit(package,digest,repo,c);return 'FIXTURE_ATOMIC_COMMIT'

def publication_spec(c,target=REF,force=False):
 check(target==REF and not force,'FORCE_OR_TARGET_OVERRIDE')
 check(len(c)==40 and all(x in '0123456789abcdef' for x in c),'COMMIT_FORMAT')
 return ['--atomic','--porcelain','--force-with-lease='+REF+':',URL,c+':'+REF]

def publish(package,digest,repo,c):
 """Call only in separately authorized task. Absent-ref CAS, no force overwrite."""
 p,plan,pre=preflight(package,digest,repo,canonical=True);verify_commit(package,digest,repo,c)
 target=remote_check(pre,c)
 if target!=c:
  # --force-with-lease=ref: is create-only CAS, never overwrite an existing ref.
  call('git','-C',repo,'-c','push.followTags=false','push',*publication_spec(c))
 remote_check(pre,c);return canonical_readback(package,digest,repo,c)

def canonical_readback(package,digest,repo,c):
 p,plan,pre=preflight(package,digest,repo,canonical=True);check(remote_check(pre,c)==c,'NOT_PUBLISHED')
 with tempfile.TemporaryDirectory() as td:
  fresh=Path(td)/'fresh.git';call('git','init','--bare',fresh)
  call('git','-C',fresh,'fetch','--no-tags',URL,REF)
  check(call('git','-C',fresh,'rev-parse','FETCH_HEAD').decode().strip()==c,'FETCH_MISMATCH')
  result=verify_commit(package,digest,fresh,c)
 check(remote_check(pre,c)==c,'POST_READBACK_DRIFT');result['canonical_effective']=True;return result

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['verify','materialize','publish','readback']);ap.add_argument('--package',required=True);ap.add_argument('--digest',required=True);ap.add_argument('--repo',required=True);ap.add_argument('--root-signature');ap.add_argument('--authority-signature');ap.add_argument('--commit');a=ap.parse_args()
 if a.mode=='verify':
  p,plan,pre=preflight(a.package,a.digest,a.repo,canonical=True);remote_check(pre);print(json.dumps({'signable':True,'signed':False,'executed':False}))
 elif a.mode=='materialize':
  check(a.root_signature and a.authority_signature,'EXTERNAL_SIGNATURES_REQUIRED');p,plan,pre=preflight(a.package,a.digest,a.repo,canonical=True);remote_check(pre);out=materialize(a.package,a.digest,a.repo,a.root_signature,a.authority_signature);remote_check(pre);print(json.dumps(out))
 elif a.mode=='publish':check(a.commit,'COMMIT_REQUIRED');print(json.dumps(publish(a.package,a.digest,a.repo,a.commit)))
 else:check(a.commit,'COMMIT_REQUIRED');print(json.dumps(canonical_readback(a.package,a.digest,a.repo,a.commit)))
