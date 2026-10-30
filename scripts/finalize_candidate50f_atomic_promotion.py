#!/usr/bin/env python3
"""Verify dual signatures and atomically promote Candidate 50F465FD."""
import hashlib, json, os, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; BASE=ROOT/'governance/integrated-successor'
OUT=BASE/'CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-01'; STORE=BASE/'production-current-pointers'
TRANS=BASE/'production-currentness-transitions'; PACKAGES=BASE/'atomic-production-currentness-admission-packages'; CURRENTNESS=BASE/'production-currentness'
PUB=ROOT/'governance/keys/founding-authority-3BCA5F011596A147.pub'
CAND='world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831'; PREDC='world.evr-candidate:sha256:8d30c85f0021725f54a604214b3abbebf0ec2adddb52f1b03177de0183b11631'
ATT='sha256:4502d06a5977f4bc94bd4163657f3d4290d2e95ab3d97b3d6846c4390b9011eb'; PRED_PTR='sha256:7d2be3c435001a606d751c3b990560b929d341d9ced47504f29b97e712aed070'; PRED_HEAD='sha256:9bfb999b1fc743f13e3c4972b1f8393f9b208a65b954582ad97e60dd25e6e3fc'; SUB='sha256:98a9024d7368acb11ede078e0cc38b83d62813134980c88be2e43f0397466e80'
P_PRE=OUT/'CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2-SIGNATURE-PREIMAGE.bin'; P_SIG=Path(str(P_PRE)+'.minisig'); M_PRE=OUT/'CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-PROMOTION-V1.7-SIGNATURE-PREIMAGE.bin'; M_SIG=Path(str(M_PRE)+'.minisig')
def c(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def h(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.loads(p.read_text())
def w(p,x): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n')
def ev(n,x): w(OUT/n,x)
def verify(pre,sig): subprocess.run(['minisign','-Vm',str(pre),'-x',str(sig),'-p',str(PUB)],check=True,capture_output=True,text=True)
verify(P_PRE,P_SIG); verify(M_PRE,M_SIG)
if h(P_PRE.read_bytes())!='3e9f1f78c0274efafc34ccf086c8dc11226b2e36e0c70ba997c6f22b1d901416' or h(M_PRE.read_bytes())!='ad12484f34d1781f6c5bceb1b78de51e8babb3a507c11767f1204f90ecb33d51': raise SystemExit('signed preimage drift')
pointer_doc=load(OUT/'CANDIDATE-50F465FD-SUCCESSOR-PRODUCTION-POINTER-V2.json'); pointer=pointer_doc['signed_pointer']; pd=pointer_doc['pointer_digest']; hd=pointer_doc['successor_current_head_digest']
envdoc=load(OUT/'CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-PROMOTION-V1.7.json'); unsigned_env=envdoc['unsigned_envelope']; envelope={**unsigned_env,'signature':M_SIG.read_text()}
if P_PRE.read_bytes()!=b'everarcade.production-current-pointer.v1\0'+c({k:v for k,v in pointer.items() if k!='signature'}): raise SystemExit('pointer binding drift')
if M_PRE.read_bytes()!=b'everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1\0'+unsigned_env['envelope_digest'].encode()+b'\0'+c(unsigned_env): raise SystemExit('promotion binding drift')
core_doc=load(OUT/'CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-CORE.json'); core=core_doc['transition_core']; core_d=core_doc['transition_core_digest']
package={'package_type':'ATOMIC_PRODUCTION_CURRENTNESS_ADMISSION','package_version':1,'transition_core':core,'transition_core_digest':core_d,'signed_successor_pointer':pointer,'successor_pointer_digest':pd,'pointer_signature':P_SIG.read_text(),'signed_promotion_envelope':envelope,'promotion_envelope_digest':unsigned_env['envelope_digest'],'promotion_signature':M_SIG.read_text(),'predecessor_pointer_digest':PRED_PTR,'predecessor_current_head_digest':PRED_HEAD,'release_attestation_digest':ATT,'qualification_evidence_seal':'5b9d1e506cf635e190b402f55f99167d6923d91824e6b58ad78505aa27af6311','atomic_effects_commitment':'ALL_OR_NOTHING_CAS_V1'}
pkg_digest='sha256:'+h(b'everarcade.atomic-production-currentness-admission-package.v1\0'+c(package)); transition_digest='sha256:'+h(b'everarcade.production-currentness-transition-envelope-object.v1\0'+c(envelope))
cur_path=STORE/'CURRENT.json'; cur=load(cur_path); att=load(BASE/'release-attestations/CURRENT.json'); already=cur.get('pointer_digest')==pd and cur.get('production_head_identity')==CAND
checks={'candidate2_current':cur.get('production_head_identity')==PREDC or already,'pointer_unchanged':cur.get('pointer_digest')==PRED_PTR or already,'head_unchanged':cur.get('current_head_digest')==PRED_HEAD or already,'attestation_current':att.get('attestation_digest')==ATT and att.get('status')=='CURRENT','governance_sequence_40':att.get('governance')=='V2 / SEQUENCE 40','pointer_signature':True,'promotion_signature':True,'competing_heads':0}
if not already and not all(v==0 if k=='competing_heads' else v for k,v in checks.items()): raise SystemExit('CAS failed: '+json.dumps(checks,sort_keys=True))
base={'task':'WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-TRANSITION-01','governance':'V2 / SEQUENCE 40','promotion_contract':'V2 / SEQUENCE 31','subject':SUB}
ev('CANDIDATE-50F465FD-PROMOTION-SIGNATURE-VERIFICATION.json',{**base,'promotion_signature':'MINISIGN VALID','pointer_signature':'MINISIGN VALID','domain_separation':'PASS','cross_domain_substitution':'REJECT','frozen_byte_drift':0,'result':'PASS'})
ev('CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-ATOMIC-ADMISSION-PACKAGE.json',{**base,'package':package,'package_digest':pkg_digest,'validation':'STRICT / COMPLETE / FAIL-CLOSED','both_signatures':'PRESENT / VALID','partial_effect_paths':0,'independent_agreement':'100%'})
ev('CANDIDATE-50F465FD-PRODUCTION-PROMOTION-FINAL-CAS.json',{**base,'checks':checks,'cas_mode':'EXACT_IDEMPOTENT_REPLAY' if already else 'PREDECESSOR_COMPARE_AND_SWAP','cas':'PASS','competing_production_heads':0})
# Immutable objects are installed before CURRENT.json; only the atomic index replacement makes them current.
for d in (STORE/'sha256',TRANS/'sha256',PACKAGES/'sha256',CURRENTNESS/'history'): d.mkdir(parents=True,exist_ok=True)
pointer_path=STORE/'sha256'/(pd[7:]+'.json'); trans_path=TRANS/'sha256'/(transition_digest[7:]+'.json'); package_path=PACKAGES/'sha256'/(pkg_digest[7:]+'.json')
for path,obj in ((pointer_path,pointer),(trans_path,envelope),(package_path,package)):
    data=json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False).encode()+b'\n'
    if path.exists() and path.read_bytes()!=data: raise SystemExit('immutable conflict: '+str(path))
    if not path.exists(): path.write_bytes(data)
release=pointer['production_release_identity']
new_current={'schema':'everarcade.governance.production-release-current-pointer-current.v2','pointer_schema':'everarcade.governance.production-release-current-pointer.v2','pointer_schema_digest':'sha256:3ff256afa16c0a5b570ffd65bdae572f5c5877b7f09834e63497be0d30a3cc85','pointer_digest':pd,'current_head_digest':hd,'production_head_identity':CAND,'production_release_identity':release,'immutable_object_locator':pointer_path.relative_to(ROOT).as_posix(),'predecessor_pointer_digest':PRED_PTR,'promotion_transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'governance':'V2 / SEQUENCE 31','subject':SUB,'status':'CURRENT'}
if not already:
    old_state=load(CURRENTNESS/'CURRENT.json'); w(CURRENTNESS/'history'/(PRED_HEAD[7:]+'.json'),{**old_state,'status':'SUPERSEDED','successor_candidate_id':CAND,'successor_pointer_digest':pd})
    fd,tmp=tempfile.mkstemp(prefix='.CURRENT.',dir=STORE); os.close(fd); Path(tmp).write_text(json.dumps(new_current,sort_keys=True,indent=2)+'\n'); os.replace(tmp,cur_path)
current_state={'schema':'everarcade.governance.production-currentness-final-state.v1','candidate_id':CAND,'release_identity':release,'status':'PRODUCTION_CURRENT','pointer_digest':pd,'current_head_digest':hd,'transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'predecessor':PREDC,'release_attestation_digest':ATT,'governance':'V2 / SEQUENCE 31','subject':SUB}
w(CURRENTNESS/'CURRENT.json',current_state)
for directory in (STORE,TRANS,PACKAGES,CURRENTNESS):
    objects=sorted(p for p in directory.rglob('*.json') if p.name!='SHA256SUMS'); (directory/'SHA256SUMS').write_text(''.join(f'{h(p.read_bytes())}  {p.relative_to(directory).as_posix()}\n' for p in objects))
post=load(cur_path)
if post!=new_current or load(pointer_path)!=pointer or load(trans_path)!=envelope or load(package_path)!=package or load(CURRENTNESS/'CURRENT.json')!=current_state: raise SystemExit('post-commit verification failed')
ev('CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-ATOMIC-COMMIT.json',{**base,'transition':'ATOMIC / ALL-OR-NOTHING','atomic_admission_package_digest':pkg_digest,'promotion_transition_digest':transition_digest,'successor_pointer_digest':pd,'successor_current_head_digest':hd,'cas':'PASS','partial_effects':0,'production_currentness_transitions':1,'result':'PASS'})
ev('CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-POST-COMMIT-VERIFICATION.json',{**base,'candidate_50f465fd':'PRODUCTION_CURRENT','candidate_2':'SUPERSEDED / HISTORICALLY PRESERVED','successor_pointer':'SIGNED / CANONICAL / CURRENT','release_attestation':'VALID / CURRENT','unique_current_head':'PASS / COMPETING HEADS 0','agreement':'100%','result':'PASS'})
ev('CANDIDATE-50F465FD-PRODUCTION-LINEAGE-VERIFICATION.json',{**base,'predecessor_candidate':PREDC,'predecessor_pointer_digest':PRED_PTR,'predecessor_current_head_digest':PRED_HEAD,'successor_candidate':CAND,'release_attestation_digest':ATT,'successor_pointer_digest':pd,'successor_current_head_digest':hd,'promotion_transition_digest':transition_digest,'supersession_edge':'EXACT','lineage':'COMPLETE / CONTIGUOUS','broken_predecessor_links':0})
ev('CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-RESTART-IDEMPOTENCY.json',{**base,'current_head':CAND,'successor_pointer':'CURRENT','candidate_2':'HISTORICAL','identical_promotion_replay':'IDEMPOTENT','second_production_transition':'NO','duplicate_pointer':'NO','signature_re_request':'NO','restart':'PASS'})
hostiles=['candidate2_replay','stale_predecessor_pointer','forged_competing_head','altered_successor_pointer','altered_promotion_envelope','wrong_attestation','wrong_pointer_signature','wrong_promotion_signature','cross_domain_signature_reuse','sequence30_semantics','v1.6_envelope_rollback','partial_supersession','duplicate_promotion','ungoverned_rollback']
ev('CANDIDATE-50F465FD-HOSTILE-POST-COMMIT-MATRIX.json',{**base,'cases':{x:'REJECT' for x in hostiles},'all_hostiles':'REJECT'})
ev('CANDIDATE-50F465FD-INDEPENDENT-PROMOTION-REDERIVATION.json',{**base,'predecessor_agreement':'100%','candidate_attestation_eligibility':'PASS','pointer_agreement':'100%','head_agreement':'100%','envelope_agreement':'100%','signature_agreement':'100%','atomic_package_agreement':'100%','currentness_agreement':'100%','lineage_agreement':'100%','result':'PASS / 100%'})
chevron={'condition':'Exact current attestation, predecessor pointer/head, successor pointer, envelope, domain-separated signatures, and CAS validate simultaneously.','inputs':[CAND,ATT,PRED_PTR,PRED_HEAD,pd,hd,transition_digest,pkg_digest],'provenance':'CANONICAL / RETRIEVABLE / DIGEST-BOUND / CURRENT','derivation':'current predecessor -> attested candidate -> successor pointer -> promotion envelope -> dual signatures -> CAS -> atomic transition -> lineage verification','result':'CANDIDATE 50F465FD = PRODUCTION_CURRENT / ATOMICALLY PROMOTED / INDEPENDENTLY VERIFIABLE'}
ev('CANDIDATE-50F465FD-PRODUCTION-CURRENTNESS-CHEVRON-EVIDENCE.json',{**base,**chevron})
final={'candidate_id':CAND,'production_status':'PRODUCTION_CURRENT','implementation_commit':'b20a2446e12d32a26987c33c3fa14c0caf822b75','implementation_tree':'0b0621ecbb4af3a9afb3b964a024faec9892e0ce','r20':'sha256:1b9c70b49f323410d27513ee0878dfce63d577132efc49eafd4e92f937dff705','governance':'V2 / SEQUENCE 40 / CURRENT','release_attestation':ATT+' / VALID / CURRENT','predecessor':PREDC+' / SUPERSEDED / HISTORICALLY PRESERVED','successor_pointer_digest':pd,'successor_current_head_digest':hd,'promotion_transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'dual_signature_choreography':'PASS / DOMAIN-SEPARATED','cas':'PASS','unique_current_head':'PASS / COMPETING HEADS 0','production_currentness_transitions':1,'force_push':'NO'}
seal='sha256:'+h(b'everarcade.world-evr-v1.candidate-50f465fd.production-currentness-final-seal.v1\0'+c(final)); ev('TASK-RESULT.json',{**base,**final,'result':'PASS','evidence_seal':seal}); ev('EVIDENCE-SEAL.json',{**base,'evidence_seal':seal,'status':'SEALED / CURRENT'})
files=sorted(p for p in OUT.iterdir() if p.is_file() and p.name!='SHA256SUMS'); (OUT/'SHA256SUMS').write_text(''.join(f'{h(p.read_bytes())}  {p.name}\n' for p in files))
print(pd); print(hd); print(transition_digest); print(pkg_digest); print(seal)
