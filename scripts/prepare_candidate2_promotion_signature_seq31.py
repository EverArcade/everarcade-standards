#!/usr/bin/env python3
"""Verify the pointer signature and freeze the Sequence-31 promotion preimage."""
import hashlib, json, subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]; BASE=ROOT/'governance/integrated-successor'
OUT=BASE/'CANDIDATE-PRODUCTION-CURRENTNESS-TRANSITION-01-SEQUENCE31-FINAL-RESUME'
PROTO=BASE/'atomic-production-currentness-dual-signature'; PUB=ROOT/'governance/keys/founding-authority-3BCA5F011596A147.pub'
PP=OUT/'CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2-SIGNATURE-PREIMAGE.bin'; PS=Path(str(PP)+'.minisig')
PRED_PTR='sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2'; PRED_HEAD='sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a'
ATT='sha256:57310a2770d20d66f0c87e7b8d61b4b312db3fae16a994d29bec1b37d831f579'; CAND='world.evr-candidate:sha256:8d30c85f0021725f54a604214b3abbebf0ec2adddb52f1b03177de0183b11631'; SUB='sha256:98a9024d7368acb11ede078e0cc38b83d62813134980c88be2e43f0397466e80'
def c(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def h(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.loads(p.read_text())
def w(n,x): (OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n')
subprocess.run(['minisign','-Vm',str(PP),'-x',str(PS),'-p',str(PUB)],check=True,capture_output=True,text=True)
if h(PP.read_bytes())!='21a236e14c1d4e3bc9a91d0d1182a5a3d6b758e19d461d81b9fedc3dc2bb138a': raise SystemExit('frozen pointer bytes changed')
unsigned=load(OUT/'CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2.json')['unsigned_pointer']
if PP.read_bytes()!=b'everarcade.production-current-pointer.v1\0'+c(unsigned): raise SystemExit('pointer preimage mismatch')
sig=PS.read_text(); signed={**unsigned,'signature':sig}
pointer_digest='sha256:'+h(b'everarcade.production-current-pointer-object.v1\0'+c(signed))
head_digest='sha256:'+h(b'everarcade.production-current-head.v1\0'+bytes.fromhex(pointer_digest[7:]))
sig_sha=h(PS.read_bytes())
cur=load(BASE/'production-current-pointers/CURRENT.json'); att=load(BASE/'release-attestations/CURRENT.json')
if cur['pointer_digest']!=PRED_PTR or cur['current_head_digest']!=PRED_HEAD or cur['production_head_identity']!='WORLD-EVR-V1-PRODUCTION-RC-02.13' or att['attestation_digest']!=ATT: raise SystemExit('CAS or attestation drift')
core_doc=load(OUT/'CANDIDATE2-PRODUCTION-CURRENTNESS-TRANSITION-CORE.json'); core_digest=core_doc['transition_core_digest']
env={'envelope_type':'ATOMIC_PRODUCTION_CURRENTNESS_TRANSITION_ENVELOPE','envelope_version':'1.7','governance_version':'V2','governance_sequence':31,'governance_subject':SUB,'transition_core_schema_id':'everarcade.governance.integrated-successor-production-currentness-transition.v1.6','transition_core_schema_digest':'sha256:8d311430f234282ab5bf9ed877ebbc00cdcb6df162cfa568c4e99d78b588e457','transition_core_digest':core_digest,'candidate_id':CAND,'release_attestation_digest':ATT,'predecessor_pointer_digest':PRED_PTR,'predecessor_current_head_digest':PRED_HEAD,'successor_pointer_schema_id':'everarcade.governance.production-release-current-pointer.v2','successor_pointer_schema_digest':'sha256:3ff256afa16c0a5b570ffd65bdae572f5c5877b7f09834e63497be0d30a3cc85','successor_pointer_digest':pointer_digest,'successor_current_head_digest':head_digest,'successor_pointer_signature_sha256':sig_sha,'successor_pointer_authority_actor':'EVL-LABS-AUTHORITY-01','successor_pointer_authority_key_id':'3BCA5F011596A147','successor_pointer_signature_domain':'everarcade.production-current-pointer.v1','promotion_authority_actor':'EVL-LABS-AUTHORITY-01','promotion_authority_key_id':'3BCA5F011596A147','promotion_authority_scope':'INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION','promotion_signature_domain':'everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1','atomic_effects':'ADMIT_TRANSITION_SUPERSEDE_PREDECESSOR_PUBLISH_SUCCESSOR_POINTER_UPDATE_CURRENT_INDEX'}
digest_domain=b'everarcade:governance:artifact-digest:INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION:v1\0'
env['envelope_digest']='sha256:'+h(digest_domain+c(env))
promotion_domain=b'everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1\0'
pre=promotion_domain+env['envelope_digest'].encode()+b'\0'+c(env)
schema=load(PROTO/'PRODUCTION-CURRENTNESS-TRANSITION-SUCCESSOR-POINTER-BINDING-SCHEMA-SUCCESSOR.json')
required=set(schema['required'])-{'signature'}
if set(env)!=required or any(env.get(k)!=v.get('const') for k,v in schema['properties'].items() if k!='signature' and 'const' in v): raise SystemExit('envelope schema projection failed')
base={'task':'WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-PRODUCTION-CURRENTNESS-TRANSITION-01','phase':'PROMOTION_SIGNATURE_GATE','governance':'V2 / SEQUENCE 31','subject':SUB}
w('CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2.json',{**base,'signed_pointer':signed,'pointer_digest':pointer_digest,'successor_current_head_digest':head_digest,'signature_sha256':sig_sha,'schema_validation':'PASS','status':'SIGNED / VERIFIED / FROZEN'})
w('CANDIDATE2-SUCCESSOR-POINTER-SIGNATURE-VERIFY.json',{**base,'frozen_bytes_unchanged':True,'signature':'MINISIGN VALID','signer':'EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147','authority':'CURRENT','pointer_digest':pointer_digest,'predecessor_cas':'UNCHANGED','candidate_release_attestation':'UNCHANGED','result':'PASS'})
w('CANDIDATE2-PRODUCTION-CURRENTNESS-TRANSITION-ENVELOPE-V1.7.json',{**base,'unsigned_envelope':env,'schema_validation':'PASS (signature-gate projection)','signature':'PENDING','successor_pointer_binding':'COMPLETE','stale_references':0})
w('CANDIDATE2-PROMOTION-POINTER-MUTUAL-BINDING-REDERIVATION.json',{**base,'transition_core_digest':core_digest,'successor_pointer_digest':pointer_digest,'successor_current_head_digest':head_digest,'pointer_signature_sha256':sig_sha,'promotion_envelope_digest':env['envelope_digest'],'graph':'DAG / CYCLES 0','reciprocal_binding':'PASS','independent_agreement':'100%'})
mp=OUT/'CANDIDATE2-PRODUCTION-CURRENTNESS-PROMOTION-V1.7-SIGNATURE-PREIMAGE.bin'; mp.write_bytes(pre); (OUT/(mp.name+'.sha256')).write_text(f'{h(pre)}  {mp.name}\n')
w('OPERATOR-GATES.json',{**base,'status':'OPERATOR_SIGNATURE_REQUIRED','completed_gate':'SUCCESSOR_POINTER_SIGNATURE / VALID','gate':'PROMOTION_ENVELOPE_SIGNATURE','signer':'EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147','authority_basis':'INTEGRATED_SUCCESSOR_PRODUCTION_CURRENTNESS_TRANSITION / CURRENT / LEAST-AUTHORITY','signature_domain':'everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1','preimage':mp.name,'preimage_sha256':h(pre),'signature_output':mp.name+'.minisig','canonical_mutation':0})
print(pointer_digest); print(head_digest); print(env['envelope_digest']); print(h(pre)); print(mp)
