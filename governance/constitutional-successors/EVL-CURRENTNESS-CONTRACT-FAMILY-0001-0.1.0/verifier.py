"""Candidate v1 verifier: pure validation, no signing/publication/admission.
Context is a trust boundary: an independently validated canonical adapter is required
before operational use. This candidate ships a fixture adapter only; see blockers.
"""
import json,hashlib,subprocess,tempfile
from pathlib import Path
from graphlib import TopologicalSorter
from jsonschema import Draft202012Validator
ID='everarcade.currentness.candidate-generic-acyclic.v1-candidate'
DOM='everarcade:currentness:candidate-generic-acyclic:v1'
KINDS=['core','pointer','head','envelope','package']
MAXINT=9007199254740991
class Rejected(ValueError):pass
def require(ok,reason):
 if not ok:raise Rejected(reason)
def normalize(x):
 if x is None or type(x) is bool:return
 if type(x) is int:require(abs(x)<=MAXINT,'INTEGER_RANGE');return
 if type(x) is str:require(all(ord(c)<128 for c in x),'NON_ASCII');return
 if type(x) is list:
  for v in x:normalize(v)
  return
 if type(x) is dict:
  require(all(type(k) is str for k in x),'KEY_TYPE')
  for k,v in x.items():normalize(k);normalize(v)
  return
 raise Rejected('UNSUPPORTED_JSON_TYPE')
def cb(x):
 normalize(x);return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode('ascii')
def parse(raw):
 def pairs(p):
  d={}
  for k,v in p:require(k not in d,'DUPLICATE_KEY');d[k]=v
  return d
 x=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(Rejected('NUMBER')))
 require(cb(x)==raw,'NONCANONICAL_BYTES');return x
def sha(b):return 'sha256:'+hashlib.sha256(b).hexdigest()
def digest(kind,x):return sha((DOM+':'+kind).encode()+b'\0'+cb(x))
def schema_set(p):return {k:parse((Path(p)/'schemas'/(k+'.json')).read_bytes()) for k in KINDS}
def manifest(schemas):return {k:sha(cb(s)) for k,s in schemas.items()}
def subject(inputs):return digest('subject',inputs)
def nonce(inputs):return digest('nonce',{'subject':subject(inputs),'order':inputs['order'],'previous_event':inputs['previous_event']})
def signature_message(role,record,ctx):
 return (DOM+':signature:'+role).encode()+b'\0'+cb({'record_digest':digest(role,record),'grant_digest':ctx['grant_digest'],'registry_digest':ctx['registry_digest'],'activation_commit':ctx['activation_commit'],'role':role})
def signature_ok(message,signature,key):
 with tempfile.TemporaryDirectory() as t:
  t=Path(t)
  for n,b in [('m',message),('s',signature.encode('ascii')),('p',key)]: (t/n).write_bytes(b)
  return subprocess.run(['minisign','-V','-q','-m',str(t/'m'),'-x',str(t/'s'),'-p',str(t/'p')],capture_output=True).returncode==0
EDGES={'core':['inputs'],'pointer':['core'],'head':['core','pointer'],'envelope':['core','pointer','head'],'pointer_signature':['pointer'],'envelope_signature':['envelope'],'package':['core','pointer','head','envelope','pointer_signature','envelope_signature']}
def acyclic(edges):
 tuple(TopologicalSorter(edges).static_order())
 require(edges==EDGES,'UNREGISTERED_DERIVATION_GRAPH')
def derive(inputs,schemas):
 # External schema hashes are inputs; schemas never contain their own hash.
 acyclic(EDGES)
 base=lambda k:{'schema':schemas[k]['$id'],'schema_sha256':sha(cb(schemas[k]))}
 core={**base('core'),'inputs':inputs,'subject':subject(inputs),'nonce':nonce(inputs)}
 pointer={**base('pointer'),'candidate':inputs['successor_candidate'],'core_digest':digest('core',core),'predecessor_pointer_digest':inputs['predecessor_pointer_digest'],'order':inputs['order']}
 head={**base('head'),'candidate':inputs['successor_candidate'],'core_digest':digest('core',core),'pointer_digest':digest('pointer',pointer),'predecessor_head_digest':inputs['predecessor_head_digest'],'order':inputs['order']}
 envelope={**base('envelope'),'core_digest':digest('core',core),'pointer_digest':digest('pointer',pointer),'head_digest':digest('head',head),'subject':core['subject'],'nonce':core['nonce'],'order':inputs['order']}
 return {'core':core,'pointer':pointer,'head':head,'envelope':envelope}
def assemble(records,signatures,schemas):
 return {'schema':schemas['package']['$id'],'schema_sha256':sha(cb(schemas['package'])),'records':records,'signatures':signatures,'effects':['replace_current_release_pointer_head','supersede_exact_predecessor','append_immutable_transition_receipt'],'package_id':digest('package-id',{'records':records,'signatures':signatures})}
def verify(package,ctx,schemas,fresh):
 acyclic(ctx['derivation_graph']);require(manifest(schemas)==ctx['schema_manifest'],'WRONG_SCHEMA_REGISTRY')
 for k in KINDS:Draft202012Validator.check_schema(schemas[k])
 Draft202012Validator(schemas['package']).validate(package)
 rec=package['records'];inputs=rec['core']['inputs']
 for k in KINDS[:-1]:Draft202012Validator(schemas[k]).validate(rec[k])
 require(inputs==ctx['expected_inputs'],'SUBJECT_BINDING')
 require(inputs['activation_commit']==ctx['activation_commit'] and inputs['contract_manifest_digest']==ctx['contract_manifest_digest'],'INACTIVE_CONTRACT')
 require(inputs['order']==ctx['next_order'] and inputs['previous_event']==ctx['previous_event'],'STALE_ORDER_OR_REPLAY')
 require(inputs['successor_candidate']!=inputs['predecessor_candidate'],'SAME_CANDIDATE')
 require(rec==derive(inputs,schemas),'DERIVATION_OR_PAYLOAD')
 require(ctx['authority_status']=='ACTIVE' and ctx['grant_scope']=='production-currentness-transition-only' and ctx['onward_delegation'] is False,'SIGNER_SCOPE')
 require(fresh==ctx['expected_prestate'] and fresh['head_count']==1,'CAS_OR_COMPETING_HEAD')
 require(inputs['predecessor_pointer_digest']==fresh['pointer'] and inputs['predecessor_head_digest']==fresh['head'] and inputs['predecessor_candidate']==fresh['candidate'],'PRESTATE_BINDING')
 require(fresh['registry_digest']==ctx['registry_digest'] and fresh['activation_commit']==ctx['activation_commit'],'AUTHORITY_PRESTATE')
 require(inputs['order']==fresh['next_order'] and inputs['previous_event']==fresh['previous_event'],'PRESTATE_ORDER')
 for role in ['pointer','envelope']:
  sig=package['signatures'][role]
  require(sig['actor']==ctx['actor'] and sig['key_sha256']==sha(ctx['public_key']) and sig['grant_digest']==ctx['grant_digest'],'WRONG_SIGNER')
  require(signature_ok(signature_message(role,rec[role],ctx),sig['minisig'],ctx['public_key']),'INVALID_SIGNATURE')
 require(package==assemble(rec,package['signatures'],schemas),'PACKAGE_BINDING')
 require(not ctx['forbidden_effects'],'BUNDLED_EFFECT')
 return {'status':'VALID_CANDIDATE_MECHANICS_ONLY','package_id':package['package_id'],'operational_admission':False,'requires':'accepted canonical context adapter plus atomic CAS execution and independent readback in separate M scope'}
def activation_guard(proposal,pre,fresh,paths):
 require(fresh==pre,'ACTIVATION_PRESTATE_DRIFT')
 require(proposal['status']=='CANDIDATE_NOT_ACCEPTED','SELF_ACCEPTANCE')
 require(proposal['parent_commit']==pre['commit'],'ACTIVATION_PARENT')
 require(proposal['target_ref'] not in fresh['canonical_refs'],'TARGET_REF_PRESENT')
 require(set(paths)==set(proposal['allowed_write_paths']),'BUNDLED_PRODUCTION_EFFECT')
 require(proposal['production_mutations']==proposal['candidate_mutations']==proposal['rev9_mutations']==proposal['Q1_mutations']==proposal['reviewer_mutations']==0,'PROTECTED_EFFECT')
 return 'CONSTRUCTION_ONLY'
if __name__=='__main__':
 raise SystemExit('NOT AN ADMISSION TOOL: unaccepted candidate verifier; conformance.py runs isolated fixture vectors only.')
