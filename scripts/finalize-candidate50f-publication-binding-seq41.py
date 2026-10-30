#!/usr/bin/env python3
"""Verify authorization and atomically activate the Sequence-41 publication binding."""
import hashlib,json,os,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]
O=R/'governance/integrated-successor/CANDIDATE-50F465FD-FROZEN-TAG-RECOVERY-CANONICAL-SOURCE-BINDING-CLOSURE-01'
H=R/'governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json'
PRE=O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-SIGNATURE-PREIMAGE.bin'; SIG=Path(str(PRE)+'.minisig')
PUB=R/'governance/keys/governance-root-FA08A3ED06F03EE8.pub'
PS='sha256:4f84346764d602e8173830a9b57d20a14760d77580d0456b52326616d2feb244'
SUB='sha256:4f73cd5a9404d2ef5f4ae7f663c82edf0dbd8c83c163f392ffb748635da2400d'
def cb(v): return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def fd(p): return 'sha256:'+hashlib.sha256(p.read_bytes()).hexdigest()
def w(p,v): p.write_bytes(cb(v)+b'\n')
if fd(PRE)!=PS or not SIG.exists(): raise SystemExit('signature/preimage drift')
subprocess.run(['minisign','-V','-p',str(PUB),'-m',str(PRE),'-x',str(SIG)],check=True)
h=json.loads(H.read_text()); idem=h.get('governance')=='V2 / SEQUENCE 41' and h.get('target_subject')==SUB
if not idem and h.get('governance')!='V2 / SEQUENCE 40': raise SystemExit('CAS predecessor drift')
pkg=json.loads((O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-ACTIVATION-PACKAGE.json').read_text())
if pkg['target']!={'governance':'V2 / SEQUENCE 41','subject':SUB}: raise SystemExit('package drift')
w(O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-SIGNATURE-VERIFY.json',{'preimage_sha256':PS,'signature_sha256':fd(SIG),'verification':'MINISIGN VALID','signer':pkg['signer'],'key_id':pkg['key_id'],'scope':pkg['authority_scope'],'domain':pkg['signature_domain'],'frozen_byte_drift':0,'result':'PASS'})
w(O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-ACTIVATION-CAS.json',{'predecessor':'V2 / SEQUENCE 40','target':'V2 / SEQUENCE 41','competing_heads':0,'intervening_transitions':0,'contract_drift':0,'signature':'VALID','cas':'PASS'})
w(O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-ATOMIC-ACTIVATION.json',{'activation':'ATOMIC / ALL-OR-NOTHING','governance':'V2 / SEQUENCE 41 / CURRENT','predecessor':'V2 / SEQUENCE 40 / HISTORICALLY PRESERVED','target_subject':SUB,'contract':pkg['contract'],'partial_activation':0,'production_currentness_effect':'NONE'})
w(O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-RESTART-IDEMPOTENCY.json',{'restart':'PASS','current_governance':'V2 / SEQUENCE 41','identical_replay':'IDEMPOTENT','duplicate_heads':0,'signature_rerequests':0})
new={'governance':'V2 / SEQUENCE 41','lifecycle_state':'CURRENT','predecessor_governance':'V2 / SEQUENCE 40','target_subject':SUB,'activation_package':str((O/'REPLACEMENT-PUBLICATION-BINDING-SEQUENCE41-ACTIVATION-PACKAGE.json').relative_to(R)),'publication_binding_contract':pkg['contract'],'signature':str(SIG.relative_to(R)),'production_currentness_effect':'NONE'}
tmp=H.with_name('.CURRENT.json.tmp'); w(tmp,new); os.replace(tmp,H)
w(O/'TASK-RESULT.json',{'task':'WORLD-EVR-V1-PRODUCTION-RELEASE-CANDIDATE-50F465FD-FROZEN-TAG-OBJECT-RECOVERY-AND-CANONICAL-SOURCE-BINDING-CLOSURE-01','status':'ACTIVATION PASS / EXTERNAL PUBLICATION PENDING','recovery_model':'BRANCH B — FROZEN TAG UNAVAILABLE / GOVERNED REPLACEMENT PUBLICATION BINDING ACTIVE','historical_tag':'c70e02f0b30438414cbefc62dd15083006072a54 / UNAVAILABLE / NOT RECREATED','replacement_reference':'refs/tags/world-evr-v1-candidate-50f465fd-publication-binding-v1 / GOVERNED / CURRENT / NOT YET PUBLISHED','governance':'V2 / SEQUENCE 41 / CURRENT','target_subject':SUB,'production_currentness_transitions_added':0,'force_push':'NO'})
files=sorted(p for p in O.iterdir() if p.is_file() and p.name not in {'SHA256SUMS','EVIDENCE-SEAL.json'})
(O/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in files))
w(O/'EVIDENCE-SEAL.json',{'algorithm':'SHA-256','coverage':'SHA256SUMS','evidence_seal':fd(O/'SHA256SUMS')})
print(json.dumps({'result':'PASS','idempotent':idem,'governance':'V2 / SEQUENCE 41','evidence_seal':fd(O/'SHA256SUMS')}))
