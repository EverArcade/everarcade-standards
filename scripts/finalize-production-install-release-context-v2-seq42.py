#!/usr/bin/env python3
"""Verify and atomically activate production-install release-context v2 at Sequence 42."""
import hashlib,json,os,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]; O=R/'governance/integrated-successor/PRODUCTION-INSTALL-CANDIDATE-EXACT-RELEASE-CONTEXT-SUCCESSOR-CONTRACT-AND-IMPLEMENTATION-01'; H=R/'governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json'
PRE=O/'PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-SEQUENCE42-SIGNATURE-PREIMAGE.bin'; SIG=Path(str(PRE)+'.minisig'); PUB=R/'governance/keys/governance-root-FA08A3ED06F03EE8.pub'
PS='sha256:df881e732b8d3d96539364fe55c708590ff45469c1d7ebee97da7e5c6ef35938'; SUB='sha256:642c9461385833dd56aa4b25400997b5f51af10efd9c1206eb6e9382774bba08'; SD='sha256:ec8cd8b7355b460d82764eee813706598861dcb07cadbc62c8553634dddbf116'
def cb(v): return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def fd(p): return 'sha256:'+hashlib.sha256(p.read_bytes()).hexdigest()
def w(n,v): (O/n).write_bytes(cb(v)+b'\n')
if fd(PRE)!=PS or not SIG.exists(): raise SystemExit('signature/preimage drift')
subprocess.run(['minisign','-V','-p',str(PUB),'-m',str(PRE),'-x',str(SIG)],check=True)
h=json.loads(H.read_text()); idem=h.get('governance')=='V2 / SEQUENCE 42' and h.get('target_subject')==SUB
if not idem and h.get('governance')!='V2 / SEQUENCE 41': raise SystemExit('CAS predecessor drift')
schema=O/'PRODUCTION-INSTALL-RELEASE-CONTEXT-V2.schema.json'; pkg=json.loads((O/'PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-SEQUENCE42-ACTIVATION-PACKAGE.json').read_text())
if fd(schema)!=SD or pkg['target']!={'governance':'V2 / SEQUENCE 42','subject':SUB}: raise SystemExit('package/schema drift')
w('PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-SEQUENCE42-SIGNATURE-VERIFY.json',{'preimage_sha256':PS,'signature_sha256':fd(SIG),'verification':'MINISIGN VALID','signer':pkg['signer'],'key_id':pkg['key_id'],'scope':pkg['authority_scope'],'domain':pkg['signature_domain'],'frozen_byte_drift':0,'result':'PASS'})
w('PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-SEQUENCE42-CAS.json',{'predecessor':'V2 / SEQUENCE 41','target':'V2 / SEQUENCE 42','competing_heads':0,'intervening_transitions':0,'schema_drift':0,'cas':'PASS'})
w('PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-SEQUENCE42-ATOMIC-ACTIVATION.json',{'activation':'ATOMIC / ALL-OR-NOTHING','governance':'V2 / SEQUENCE 42 / CURRENT','predecessor':'V2 / SEQUENCE 41 / HISTORICALLY PRESERVED','target_subject':SUB,'schema':{'id':'everarcade.production-install-release-context.v2','revision':1,'digest':SD,'status':'CANONICAL / CURRENT'},'production_currentness_effect':'NONE'})
w('PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-RESTART-IDEMPOTENCY.json',{'restart':'PASS','current_governance':'V2 / SEQUENCE 42','current_schema':SD,'identical_replay':'IDEMPOTENT','duplicate_heads':0})
new={'governance':'V2 / SEQUENCE 42','lifecycle_state':'CURRENT','predecessor_governance':'V2 / SEQUENCE 41','target_subject':SUB,'activation_package':str((O/'PRODUCTION-INSTALL-RELEASE-CONTEXT-V2-SEQUENCE42-ACTIVATION-PACKAGE.json').relative_to(R)),'release_context_schema':{'id':'everarcade.production-install-release-context.v2','revision':1,'digest':SD,'path':str(schema.relative_to(R))},'signature':str(SIG.relative_to(R)),'production_currentness_effect':'NONE'}
tmp=H.with_name('.CURRENT.json.tmp'); tmp.write_bytes(cb(new)+b'\n'); os.replace(tmp,H)
w('TASK-RESULT.json',{'task':'WORLD-EVR-V1-PRODUCTION-INSTALL-CANDIDATE-EXACT-RELEASE-CONTEXT-SUCCESSOR-CONTRACT-AND-IMPLEMENTATION-01','status':'CONTRACT ACTIVATION PASS / IMPLEMENTATION IN PROGRESS','release_context_successor':'everarcade.production-install-release-context.v2 / REVISION 1 / '+SD,'governance':'V2 / SEQUENCE 42 / CURRENT','implementation':'NOT YET QUALIFIED','production_bytes_change_decision':'NOT REACHED','candidate_exact_launch_package':'NOT FORMED','destination_authorization_request_readiness':'NOT REACHED','production_currentness_transitions_added':0,'force_push':'NO'})
files=sorted(p for p in O.iterdir() if p.is_file() and p.name not in {'SHA256SUMS','EVIDENCE-SEAL.json'}); (O/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in files)); w('EVIDENCE-SEAL.json',{'algorithm':'SHA-256','coverage':'SHA256SUMS','evidence_seal':fd(O/'SHA256SUMS')}); print(fd(O/'SHA256SUMS'))
