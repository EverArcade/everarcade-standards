"""Candidate reference verifier; fixture mode never establishes real governance acceptance.
The external root/acceptance adapter must establish accepted context before live use.
"""
from pathlib import Path
import json,hashlib,subprocess,tempfile,sys
import jsonschema
HERE=Path(__file__).resolve().parent
DIMENSIONS=['actor','key','principal','organization','account','host','session','lane','role_inventory','credential_custody']
PROHIBITED=['creator','source_mutator','formation_signer','qualifier','publisher','promoter','authority_issuer','policy_constructor','policy_acceptor']
ALLOWED=['current-evidence-review','reviewer-evidence-report']
def strict_load(text):
 def pairs(items):
  out={}
  for k,v in items:
   if k in out:raise ValueError('DUPLICATE_KEY')
   out[k]=v
  return out
 return json.loads(text,object_pairs_hook=pairs,parse_float=lambda _:(_ for _ in ()).throw(ValueError('FLOAT')))
def canonical(x):
 def scan(v):
  if isinstance(v,str) and any(ord(c)>127 for c in v):raise ValueError('NON_ASCII')
  if isinstance(v,float):raise ValueError('FLOAT')
  if isinstance(v,dict):
   for k,w in v.items():scan(k);scan(w)
  if isinstance(v,list):
   for w in v:scan(w)
 scan(x);return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def digest(x):return 'sha256:'+hashlib.sha256(canonical(x)).hexdigest()
def payload(x):return b'everarcade:reviewer-primitive:v1\0'+canonical(x)
def keyid(pub):return 'sha256:'+hashlib.sha256(b'minisign-ed25519/v1\0'+pub.encode()).hexdigest()
def order(x):return (x['sequence'],x['event'])
def verify_signature(obj,env,pub):
 if env['object_digest']!=digest(obj) or env['key_id']!=keyid(pub) or env['algorithm']!='minisign-ed25519/v1':return False
 with tempfile.TemporaryDirectory() as t:
  p=Path(t);(p/'m').write_bytes(payload(obj));(p/'s').write_text(env['signature']);(p/'p').write_text(pub)
  return subprocess.run(['minisign','-V','-q','-m',str(p/'m'),'-x',str(p/'s'),'-p',str(p/'p')],capture_output=True).returncode==0
class Reject(Exception):pass
def require(test,reason):
 if not test:raise Reject(reason)
def eligibility(identity,inventory,independence,custody,ctx):
 # A complete, issuer-verified inventory is required by caller before this evaluation.
 if custody.get('controller')=='operator':return 'INELIGIBLE'
 for row in inventory['roles']:
  if row['role'] in PROHIBITED and any(row[k]==identity[k] for k in ['reviewer_actor_id','principal','credential']):return 'INELIGIBLE'
 if any(d['result']=='CONFLICT' for d in independence['dimensions']):return 'INELIGIBLE'
 if not inventory['complete'] or set(inventory['covered_roles'])!=set(PROHIBITED):return 'EVIDENCE_INCOMPLETE'
 if set(d['requirement'] for d in independence['dimensions'])!=set(DIMENSIONS) or len(independence['dimensions'])!=len(DIMENSIONS):return 'EVIDENCE_INCOMPLETE'
 if any(d['result'] not in ['PASS','NOT_APPLICABLE'] or d['limitations'] or not d['sources'] for d in independence['dimensions']):return 'EVIDENCE_INCOMPLETE'
 if any(d['result']=='NOT_APPLICABLE' and d['requirement']!='organization' for d in independence['dimensions']):return 'EVIDENCE_INCOMPLETE'
 if custody['controller']!='reviewer' or custody['actor']!=identity['reviewer_actor_id'] or custody['credential']!=identity['credential']:return 'EVIDENCE_INCOMPLETE'
 if not ctx['independent_obtainability']:return 'EVIDENCE_INCOMPLETE'
 return 'ELIGIBLE'
def evaluate(bundle,mode='live'):
 try:
  ctx=bundle['context']; require(mode in ['live','fixture'],'MODE')
  # This candidate can never be accepted by a field supplied in a bundle.
  primitive=json.loads((HERE/'WORLD-EVR-V1-Q1-GOVERNED-REVIEWER-PRIMITIVE-v1.json').read_text())
  require(mode=='fixture','CANDIDATE_NOT_ACCEPTED')
  require(ctx['fixture_only'] is True,'FIXTURE_CONTEXT_REQUIRED')
  require(verify_signature(ctx,bundle['context_signature'],bundle['fixture_root_public_key']),'UNTRUSTED_CONTEXT')
  require(ctx['primitive_digest']=='sha256:'+hashlib.sha256((HERE/'WORLD-EVR-V1-Q1-GOVERNED-REVIEWER-PRIMITIVE-v1.json').read_bytes()).hexdigest(),'PRIMITIVE_MISMATCH')
  require(ctx['grant']['powers']==['reviewer_designate','reviewer_seed_enroll','reviewer_activate','reviewer_suspend','reviewer_revoke','reviewer_supersede','reviewer_rotate'],'AUTHORITY_SCOPE')
  require(ctx['grant']['redelegation'] is False,'REDELEGATION')
  require(ctx['scope']==primitive['fixed_scope'],'PROFILE_SCOPE')
  schemas={json.loads(p.read_text())['$id']:json.loads(p.read_text()) for p in (HERE/'schemas').glob('*.json')}
  objects=bundle['objects']; envelopes=bundle['envelopes']; aliases=bundle['records']
  for h,obj in objects.items():
   require(h==digest(obj),'OBJECT_DIGEST')
   require(obj['schema'] in schemas,'UNKNOWN_SCHEMA');jsonschema.validate(obj,schemas[obj['schema']])
   env=envelopes[h];jsonschema.validate(env,schemas['everarcade.reviewer-signature-envelope.v1'])
   require(obj['issuer'] in ctx['public_keys'],'UNAUTHORIZED_ISSUER')
   require(verify_signature(obj,env,ctx['public_keys'][obj['issuer']]),'INVALID_SIGNATURE')
  def obj(name):
   require(name in aliases and aliases[name] in objects,'MISSING_'+name.upper());return objects[aliases[name]]
  identity=obj('identity');ind=obj('independence');inv=obj('inventory');cust=obj('custody');credential=obj('credential');boot=obj('bootstrap')
  require(identity['credential']==aliases['credential'],'WRONG_KEY')
  require(identity['immutable_identity'] in ctx['acquired_inputs'],'IDENTITY_UNAVAILABLE')
  require(credential['key_id']==keyid(credential['public_key']),'WRONG_KEY')
  require(credential['predecessor']==ctx['governance_predecessor'],'CONTROL_PROOF_PREDECESSOR')
  require(credential['public_key']==ctx['public_keys']['reviewer'],'WRONG_KEY')
  require(credential['actor']==identity['reviewer_actor_id'] and credential['status']=='ACTIVE','KEY_INACTIVE')
  require(credential['issuer']==identity['reviewer_actor_id'] and cust['issuer']==identity['reviewer_actor_id'],'CREDENTIAL_CONTROL_PROOF')
  require(identity['issuer']=='rpa' and inv['issuer']=='assessor' and ind['issuer']=='assessor','EVIDENCE_ISSUER')
  require(ind['role_inventory']==aliases['inventory'] and ind['identity']==aliases['identity'],'INDEPENDENCE_BINDING')
  for row in ind['dimensions']:
   require(all(h in objects for h in row['sources']),'MISSING_EVIDENCE_SOURCE')
  require(inv['scope']==ctx['scope'] and inv['coverage_end']==ctx['current_order'],'ROLE_COVERAGE')
  require(ctx['principal_map']['rpa']!=identity['principal'] and ctx['principal_map']['assessor'] not in [identity['principal'],ctx['principal_map']['rpa']],'AUTHORITY_SEPARATION')
  for row in inv['roles']:
   require(row['principal'] not in [ctx['principal_map']['rpa'],ctx['principal_map']['assessor']],'PROVISIONER_CONFLICT')
  elig=eligibility(identity,inv,ind,cust,ctx);require(elig=='ELIGIBLE',elig)
  require(boot['hidden_local_state'] is False,'HIDDEN_BOOTSTRAP')
  require(set(boot['pins'])==set(['policy','primitive','root','schemas','historical_manifest','lane_instructions','constitutional_acceptance']),'BOOTSTRAP_PINS')
  require(boot['pins']['primitive']==ctx['primitive_digest'],'BOOTSTRAP_PRIMITIVE')
  require(boot['channels']==['CANONICAL_LINEAGE'],'BOOTSTRAP_CHANNEL')
  require(all(h in ctx['acquired_inputs'] for h in boot['pins'].values()),'BOOTSTRAP_UNAVAILABLE')
  for h,raw in ctx['acquired_inputs'].items():require('sha256:'+hashlib.sha256(__import__('base64').b64decode(raw,validate=True)).hexdigest()==h,'ACQUISITION_DIGEST')
  designation=obj('designation');enrollment=obj('enrollment');activation=obj('activation');receipt=obj('receipt')
  for v in [designation,enrollment,activation]:require(v['issuer']=='rpa','UNAUTHORIZED_GOVERNANCE_ACTION')
  for v in [identity,ind,designation,enrollment,activation,cust,credential,boot,receipt]:
   require(v['scope']==ctx['scope'],'SCOPE_MISMATCH');require(v['scope']['action'] in ALLOWED,'NON_AUTHORITY_BOUNDARY')
   require(v['order']['domain']==ctx['order_domain'],'ORDER_DOMAIN')
  require(designation['identity']==aliases['identity'] and designation['independence']==aliases['independence'],'DESIGNATION_BINDING')
  require(enrollment['designation']==aliases['designation'] and enrollment['identity']==aliases['identity'],'ENROLLMENT_BINDING')
  require(enrollment['credential']==aliases['credential'],'WRONG_KEY')
  require(enrollment['bootstrap']==aliases['bootstrap'] and enrollment['recipient_receipt']==aliases['receipt'],'SEED_BINDING')
  require(enrollment['non_authority_contract']==ctx['non_authority_contract'],'NON_AUTHORITY_BOUNDARY')
  require(enrollment['provisioner']=='rpa','PROVISIONER_IDENTITY')
  require(receipt['issuer']==identity['reviewer_actor_id'] and receipt['bootstrap']==aliases['bootstrap'] and receipt['credential']==aliases['credential'],'RECIPIENT_CONTROL_RECEIPT')
  require(activation['enrollment']==aliases['enrollment'] and activation['designation']==aliases['designation'] and activation['identity']==aliases['identity'] and activation['independence']==aliases['independence'] and activation['bootstrap']==aliases['bootstrap'] and activation['bootstrap_receipt']==aliases['receipt'],'ACTIVATION_BINDING')
  chain=[identity,ind,designation,enrollment,activation]
  require(order(ctx['baseline'])<order(identity['creation_order'])<=order(identity['order']),'BACKDATED')
  require(order(credential['order'])<=order(identity['order']),'KEY_AFTER_ACTION')
  require(order(designation['order'])<order(receipt['order'])<order(enrollment['order']),'RECEIPT_ORDER')
  for a,b in zip(chain,chain[1:]):require(order(a['order'])<order(b['order']),'LIFECYCLE_ORDER')
  require(designation['predecessor']==aliases['independence'] and enrollment['predecessor']==aliases['designation'] and activation['predecessor']==aliases['enrollment'],'PREDECESSOR')
  require(order(ctx['grant']['start'])<=order(identity['order']) and order(activation['order'])<order(ctx['grant']['end']),'AUTHORITY_EXPIRED')
  require(order(activation['order'])<=order(ctx['current_order']),'FUTURE_ACTION')
  require(ctx['scope']==ctx['grant']['scope'],'AUTHORITY_SCOPE')
  require(ctx['key_status']=='ACTIVE' and ctx['reviewer_status']=='ACTIVE_REVIEWER','REVOKED_OR_SUPERSEDED')
  require(ctx['canonical_ref']=='refs/heads/governance/reviewer-enrollment-q1' and ctx['publication_commit']==ctx['readback_commit'],'CANONICAL_READBACK')
  require(set(aliases.values()).issubset(set(ctx['published_objects'])),'NOT_PUBLISHED')
  return {'result':'SIMULATED_ACTIVE_REVIEWER','eligibility':'ELIGIBLE','real_enrollment':False}
 except Reject as e:return {'result':'REJECTED','reason':str(e),'real_enrollment':False}
 except (KeyError,ValueError,TypeError,jsonschema.ValidationError) as e:return {'result':'REJECTED','reason':'SCHEMA_OR_EVIDENCE_INCOMPLETE','real_enrollment':False}
def main():
 bundle=strict_load(Path(sys.argv[1]).read_text());print(json.dumps(evaluate(bundle,sys.argv[2] if len(sys.argv)>2 else 'live')))
if __name__=='__main__':main()
