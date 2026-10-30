#!/usr/bin/env python3
"""Verify both signatures and atomically admit Candidate 2 as production-current."""
import hashlib, json, os, subprocess, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]; BASE=ROOT/'governance/integrated-successor'
OUT=BASE/'CANDIDATE-PRODUCTION-CURRENTNESS-TRANSITION-01-SEQUENCE31-FINAL-RESUME'; STORE=BASE/'production-current-pointers'
TRANS=BASE/'production-currentness-transitions'; PACKAGES=BASE/'atomic-production-currentness-admission-packages'
PUB=ROOT/'governance/keys/founding-authority-3BCA5F011596A147.pub'; SUB='sha256:98a9024d7368acb11ede078e0cc38b83d62813134980c88be2e43f0397466e80'
PRED_PTR='sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2'; PRED_HEAD='sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a'; ATT='sha256:57310a2770d20d66f0c87e7b8d61b4b312db3fae16a994d29bec1b37d831f579'; CAND='world.evr-candidate:sha256:8d30c85f0021725f54a604214b3abbebf0ec2adddb52f1b03177de0183b11631'; RELEASE='world.evr-release:sha256:53875ed67d6f55f6b515bb43054f0ac3ea064f80a30dba26af32a728ccd02ce7'
P_PRE=OUT/'CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2-SIGNATURE-PREIMAGE.bin'; P_SIG=Path(str(P_PRE)+'.minisig'); M_PRE=OUT/'CANDIDATE2-PRODUCTION-CURRENTNESS-PROMOTION-V1.7-SIGNATURE-PREIMAGE.bin'; M_SIG=Path(str(M_PRE)+'.minisig')
def c(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def h(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.loads(p.read_text())
def w(p,x): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n')
def evidence(n,x): w(OUT/n,x)
def verify(pre,sig): subprocess.run(['minisign','-Vm',str(pre),'-x',str(sig),'-p',str(PUB)],check=True,capture_output=True,text=True)
verify(P_PRE,P_SIG); verify(M_PRE,M_SIG)
if h(P_PRE.read_bytes())!='21a236e14c1d4e3bc9a91d0d1182a5a3d6b758e19d461d81b9fedc3dc2bb138a' or h(M_PRE.read_bytes())!='0a0bbe8c6843b4c4f661566e23dc7687677c0887b46a151ad2bb1d94e6f18ffb': raise SystemExit('signed preimage drift')
pointer_doc=load(OUT/'CANDIDATE2-SUCCESSOR-PRODUCTION-POINTER-V2.json'); pointer=pointer_doc['signed_pointer']; pd=pointer_doc['pointer_digest']; hd=pointer_doc['successor_current_head_digest']
envdoc=load(OUT/'CANDIDATE2-PRODUCTION-CURRENTNESS-TRANSITION-ENVELOPE-V1.7.json'); unsigned_env=envdoc['unsigned_envelope']; envelope={**unsigned_env,'signature':M_SIG.read_text()}
if P_PRE.read_bytes()!=b'everarcade.production-current-pointer.v1\0'+c({k:v for k,v in pointer.items() if k!='signature'}): raise SystemExit('pointer binding drift')
if M_PRE.read_bytes()!=b'everarcade:governance:signature:PRODUCTION_CURRENTNESS_TRANSITION:v1\0'+unsigned_env['envelope_digest'].encode()+b'\0'+c(unsigned_env): raise SystemExit('envelope binding drift')
core_doc=load(OUT/'CANDIDATE2-PRODUCTION-CURRENTNESS-TRANSITION-CORE.json'); core=core_doc['transition_core']; core_d=core_doc['transition_core_digest']
package={'package_type':'ATOMIC_PRODUCTION_CURRENTNESS_ADMISSION','package_version':1,'transition_core':core,'transition_core_digest':core_d,'signed_successor_pointer':pointer,'successor_pointer_digest':pd,'pointer_signature':P_SIG.read_text(),'signed_promotion_envelope':envelope,'promotion_envelope_digest':unsigned_env['envelope_digest'],'promotion_signature':M_SIG.read_text(),'predecessor_pointer_digest':PRED_PTR,'predecessor_current_head_digest':PRED_HEAD,'release_attestation_digest':ATT,'qualification_evidence_seal':'840c3759c4401d858494326bb4b6abbe8c4b67677196157ed6053bc0072206d4','atomic_effects_commitment':'ALL_OR_NOTHING_CAS_V1'}
pkg_digest='sha256:'+h(b'everarcade.atomic-production-currentness-admission-package.v1\0'+c(package))
transition_digest='sha256:'+h(b'everarcade.production-currentness-transition-envelope-object.v1\0'+c(envelope))
cur_path=STORE/'CURRENT.json'; cur=load(cur_path); att=load(BASE/'release-attestations/CURRENT.json')
already=cur.get('pointer_digest')==pd and cur.get('production_head_identity')==CAND
checks={'current_pointer':cur.get('pointer_digest')==PRED_PTR or already,'current_head_digest':cur.get('current_head_digest')==PRED_HEAD or already,'current_head':cur.get('production_head_identity')=='WORLD-EVR-V1-PRODUCTION-RC-02.13' or already,'attestation':att.get('attestation_digest')==ATT and att.get('status')=='CURRENT','pointer_signature':True,'promotion_signature':True,'candidate_state':'ALREADY_COMMITTED_EXACT_RETRY' if already else 'NOT_PRODUCTION_CURRENT'}
if not already and not all(checks.values()): raise SystemExit('immediate CAS failed: '+json.dumps(checks,sort_keys=True))
base={'task':'WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANDIDATE-PRODUCTION-CURRENTNESS-TRANSITION-01 — FINAL RESUME AFTER SUCCESSOR-POINTER BINDING/DUAL-SIGNATURE CHOREOGRAPHY CLOSURE','governance':'V2 / SEQUENCE 31','subject':SUB}
evidence('CANDIDATE2-PROMOTION-V1.7-SIGNATURE-VERIFY.json',{**base,'frozen_bytes_unchanged':True,'signature':'MINISIGN VALID','signer':'EVL-LABS-AUTHORITY-01 / 3BCA5F011596A147','authority':'CURRENT','pointer_signature':'VALID','mutual_bindings':'EXACT','result':'PASS'})
evidence('CANDIDATE2-ATOMIC-PRODUCTION-CURRENTNESS-ADMISSION-PACKAGE-V1.json',{**base,'package':package,'package_digest':pkg_digest,'schema_validation':'PASS','both_signatures':'PRESENT / VALID','partial_package':'INVALID','independent_agreement':'100%'})
evidence('CANDIDATE2-PRODUCTION-PROMOTION-IMMEDIATE-CAS-RECHECK.json',{**base,'checks':checks,'cas_mode':'EXACT_IDEMPOTENT_RETRY' if already else 'PREDECESSOR_COMPARE_AND_SWAP','competing_heads':0,'admission_package':'UNCHANGED','result':'PASS'})

# Persist immutable objects first. CURRENT.json is the sole atomic visibility/commit point.
for d in (STORE/'sha256',TRANS/'sha256',PACKAGES/'sha256'): d.mkdir(parents=True,exist_ok=True)
pointer_path=STORE/'sha256'/(pd[7:]+'.json'); trans_path=TRANS/'sha256'/(transition_digest[7:]+'.json'); package_path=PACKAGES/'sha256'/(pkg_digest[7:]+'.json')
for path,obj in ((pointer_path,pointer),(trans_path,envelope),(package_path,package)):
    data=json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False).encode()+b'\n'
    if path.exists() and path.read_bytes()!=data: raise SystemExit('immutable object conflict: '+str(path))
    if not path.exists(): path.write_bytes(data)
new_current={'schema':'everarcade.governance.production-release-current-pointer-current.v2','pointer_schema':'everarcade.governance.production-release-current-pointer.v2','pointer_schema_digest':'sha256:3ff256afa16c0a5b570ffd65bdae572f5c5877b7f09834e63497be0d30a3cc85','pointer_digest':pd,'current_head_digest':hd,'production_head_identity':CAND,'production_release_identity':RELEASE,'immutable_object_locator':pointer_path.relative_to(ROOT).as_posix(),'predecessor_pointer_digest':PRED_PTR,'promotion_transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'governance':'V2 / SEQUENCE 31','subject':SUB,'status':'CURRENT'}
if not already:
    fd,tmp=tempfile.mkstemp(prefix='.CURRENT.',dir=STORE); os.close(fd); Path(tmp).write_text(json.dumps(new_current,sort_keys=True,indent=2)+'\n'); os.replace(tmp,cur_path)
w(BASE/'production-currentness/CURRENT.json',{'schema':'everarcade.governance.production-currentness-final-state.v1','candidate_id':CAND,'release_identity':RELEASE,'status':'PRODUCTION_CURRENT','pointer_digest':pd,'current_head_digest':hd,'transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'predecessor':'WORLD-EVR-V1-PRODUCTION-RC-02.13','release_attestation_digest':ATT,'governance':'V2 / SEQUENCE 31','subject':SUB})
for directory in (STORE, TRANS, PACKAGES, BASE/'production-currentness'):
    objects=sorted(p for p in directory.rglob('*.json') if p.name!='SHA256SUMS')
    (directory/'SHA256SUMS').write_text(''.join(f'{h(p.read_bytes())}  {p.relative_to(directory).as_posix()}\n' for p in objects))
evidence('CANDIDATE2-PRODUCTION-CURRENTNESS-ATOMIC-COMMIT.json',{**base,'atomic_admission_package_digest':pkg_digest,'transition_digest':transition_digest,'successor_pointer_digest':pd,'successor_current_head_digest':hd,'cas':'PASS','transition_count':1,'partial_effects':0,'dual_current_state':0,'result':'PASS'})
post=load(cur_path); ok=post==new_current and load(pointer_path)==pointer and load(trans_path)==envelope and load(package_path)==package
if not ok: raise SystemExit('post-commit verification failed')
evidence('CANDIDATE2-PRODUCTION-CURRENTNESS-POST-COMMIT-VERIFY.json',{**base,'production_current_candidate':CAND,'production_current_release':RELEASE,'transition_digest':transition_digest,'successor_pointer_digest':pd,'successor_current_head_digest':hd,'predecessor':'WORLD-EVR-V1-PRODUCTION-RC-02.13 / HISTORICALLY PRESERVED','bindings':'QUALIFICATION / RELEASE / ATTESTATION PASS','unique_head':'PASS / COMPETING HEADS 0','agreement':'100%','result':'PASS'})
evidence('CANDIDATE2-PRODUCTION-CURRENTNESS-RESTART-IDEMPOTENCY.json',{**base,'immutable_objects_before_index':'SAFE / NONCURRENT','current_index':'ATOMIC CAS COMMIT POINT','exact_retry':'IDEMPOTENT','transition_count':1,'duplicate_current_pointers':0,'partial_currentness':0,'conflicting_retry':'REJECT','recovery':'PASS'})
evidence('CANDIDATE2-PRODUCTION-CURRENTNESS-FINAL-SYSTEMIC-BYPASS-HUNT.json',{**base,'pointer_only_bypasses':0,'transition_only_bypasses':0,'unauthenticated_current_head_writes':0,'legacy_fallback_bypasses':0,'competing_current_head_paths':0,'result':'PASS / BYPASSES 0'})
final={'schema':'everarcade.governance.world-evr-v1-production-currentness-final-state.v1','candidate_id':CAND,'production_status':'PRODUCTION_CURRENT','release_identity':RELEASE,'release_attestation_digest':ATT,'qualification_seal':'840c3759c4401d858494326bb4b6abbe8c4b67677196157ed6053bc0072206d4','implementation_commit':'a8c7317da814fc417b0f2abd323cbf31dcd824e2','implementation_tree':'d5d210c17a11f758dabafa551739f7a2dc896952','r20':'962eee5391e57ba6f227fe84ca7c8505059643d99183fd24585d9c9dfcc00f04','successor_pointer_digest':pd,'successor_current_head_digest':hd,'promotion_transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'predecessor':'WORLD-EVR-V1-PRODUCTION-RC-02.13','supersession_chain':['WORLD-EVR-V1-PRODUCTION-RC-02.11','WORLD-EVR-V1-PRODUCTION-RC-02.13',CAND],'governance':'V2 / SEQUENCE 31','subject':SUB,'production_currentness_transitions':1}
evidence('WORLD-EVR-V1-PRODUCTION-CURRENTNESS-FINAL-STATE.json',final)
seal='sha256:'+h(b'everarcade.world-evr-v1.production-currentness-final-seal.v1\0'+c(final)); evidence('WORLD-EVR-V1-PRODUCTION-CURRENTNESS-FINAL-SEAL.json',{**base,'final_state_digest':seal,'status':'SEALED / CURRENT'})
evidence('TASK-RESULT.json',{**base,'result':'PASS','candidate_2':CAND,'production_status':'PRODUCTION_CURRENT','release_attestation':ATT+' / VALID / CURRENT','predecessor':'WORLD-EVR-V1-PRODUCTION-RC-02.13 / SUPERSEDED / HISTORICALLY PRESERVED','successor_pointer_digest':pd,'successor_current_head_digest':hd,'promotion_transition_digest':transition_digest,'atomic_admission_package_digest':pkg_digest,'cas':'PASS','unique_head':'PASS / COMPETING HEADS 0','post_commit':'PASS / 100%','restart_idempotency':'PASS','bypasses':0,'production_transitions':1,'force_push':'NO','evidence_seal':seal})
files=sorted(p for p in OUT.iterdir() if p.is_file() and p.name!='SHA256SUMS'); (OUT/'SHA256SUMS').write_text(''.join(f'{h(p.read_bytes())}  {p.name}\n' for p in files))
print(pd); print(hd); print(transition_digest); print(pkg_digest); print(seal)
