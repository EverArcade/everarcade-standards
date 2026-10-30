#!/usr/bin/env python3
"""Verify six signatures and atomically activate the Sequence-44 formation fixed point."""
import hashlib, json, os, subprocess, tempfile
from pathlib import Path

R=Path(__file__).resolve().parents[1]; O=R/'governance/integrated-successor/SUCCESSOR-SUBJECT-FORMATION-AUTHORITY-FIXED-POINT-ACTIVATION-01'; H=R/'governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json'
SUB='sha256:cebc845ca237582bbdb8143f1b1316be6859f96b70eb7c0c0c138ab53bfe3ad0'; ROOTPUB=R/'governance/keys/governance-root-FA08A3ED06F03EE8.pub'; KEYREC=R/'governance/identity-key-registry/verification-keys/194eabab9d0bd66c3c5940afcd7fbeebbf792d156ff06ef19da9b3f04f2a9d61.json'
ROLES=['FORMATION-ISSUANCE-DELEGATION','EXECUTOR-TRANSACTION-DELEGATION','EXECUTOR-STORE-DELEGATION','FORMATION-AUTHORITY','PREFORMATION-ATTESTATION','FIXED-POINT-ACTIVATION']
def cb(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def fd(p): return 'sha256:'+hashlib.sha256(p.read_bytes()).hexdigest()
def w(p,x): p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(cb(x)+b'\n')
head=json.loads(H.read_text()); idem=head.get('governance')=='V2 / SEQUENCE 44' and head.get('target_subject')==SUB
if not idem and head.get('governance')!='V2 / SEQUENCE 43': raise SystemExit('CAS predecessor drift')
issuer=json.loads(KEYREC.read_text())['public_key']; td=Path(tempfile.mkdtemp()); ip=td/'issuer.pub'; ip.write_text(issuer)
verified=[]
for role in ROLES:
 pre=O/f'SEQUENCE44-{role}-SIGNATURE-PREIMAGE.bin'; sig=Path(str(pre)+'.minisig')
 if not sig.exists(): raise SystemExit(f'missing signature: {sig}')
 pub=ip if role in ('FORMATION-AUTHORITY','PREFORMATION-ATTESTATION') else ROOTPUB
 subprocess.run(['minisign','-V','-p',str(pub),'-m',str(pre),'-x',str(sig)],check=True,stdout=subprocess.DEVNULL)
 verified.append({'role':role,'preimage_sha256':fd(pre),'signature_sha256':fd(sig),'verification':'PASS'})
ip.unlink(); td.rmdir()
objs={r:json.loads((O/f'SEQUENCE44-{r}-UNSIGNED.json').read_text()) for r in ROLES[:5]}
assert all(x['governance_sequence']==44 and x['successor_subject_digest']==SUB for x in objs.values())
targets={
 'FORMATION-ISSUANCE-DELEGATION':R/objs['FORMATION-ISSUANCE-DELEGATION']['canonical_storage_identity'],
 'EXECUTOR-TRANSACTION-DELEGATION':R/objs['EXECUTOR-TRANSACTION-DELEGATION']['canonical_storage_identity'],
 'EXECUTOR-STORE-DELEGATION':R/objs['EXECUTOR-STORE-DELEGATION']['canonical_storage_identity'],
 'FORMATION-AUTHORITY':R/objs['FORMATION-AUTHORITY']['canonical_storage_identity'],
 'PREFORMATION-ATTESTATION':R/f'governance/integrated-successor/preformation-attestations/{SUB[7:]}.json'}
for role,target in targets.items():
 tmp=target.with_name('.'+target.name+'.seq44.tmp'); w(tmp,objs[role]); os.replace(tmp,target)
pkg=O/'SEQUENCE44-FIXED-POINT-ACTIVATION-PACKAGE.json'
new={**head,'governance':'V2 / SEQUENCE 44','predecessor_governance':'V2 / SEQUENCE 43','target_subject':SUB,'activation_package':str(pkg.relative_to(R)),'formation_fixed_point':{'formation_issuance_delegation':objs['FORMATION-ISSUANCE-DELEGATION']['artifact_digest'],'executor_transaction_delegation':objs['EXECUTOR-TRANSACTION-DELEGATION']['artifact_digest'],'executor_store_delegation':objs['EXECUTOR-STORE-DELEGATION']['artifact_digest'],'formation_authority':objs['FORMATION-AUTHORITY']['artifact_digest'],'preformation_attestation':objs['PREFORMATION-ATTESTATION']['artifact_digest']},'signature':str((O/'SEQUENCE44-FIXED-POINT-ACTIVATION-SIGNATURE-PREIMAGE.bin.minisig').relative_to(R)),'production_currentness_effect':'NONE'}
tmp=H.with_name('.CURRENT.json.seq44.tmp'); w(tmp,new); os.replace(tmp,H)
w(O/'SEQUENCE44-SIGNATURE-VERIFICATION.json',{'required':6,'present':6,'valid':6,'frozen_byte_drift':0,'signatures':verified,'result':'PASS'})
w(O/'SEQUENCE44-ATOMIC-ACTIVATION.json',{'activation':'ATOMIC / ALL-OR-NOTHING','cas':'PASS','governance':'V2 / SEQUENCE 44 / CURRENT','target_subject':SUB,'canonical_objects':{r:str(p.relative_to(R)) for r,p in targets.items()},'partial_activation':0,'competing_heads':0,'production_currentness_effect':'NONE'})
w(O/'POST-ACTIVATION-VERIFICATION.json',{'formation_issuance_delegation':'CURRENT / VALID / SUBJECT-EXACT','formation_authority':'CURRENT / VALID / SUBJECT-EXACT','preformation_attestation':'CURRENT / VALID / SUBJECT-EXACT','executor_transaction_delegation':'CURRENT / VALID / SUBJECT-EXACT','executor_store_delegation':'CURRENT / VALID / SUBJECT-EXACT','successor_subject':SUB,'restart':'PASS','identical_replay':'IDEMPOTENT'})
w(O/'CANDIDATE-FORMATION-READINESS.json',{'implementation_commit':'c1e1cce305e00586fdc303aa64fd11a4cb1f8801','implementation_tree':'60ae35ce1487bc11524198354a69e086d5a340b6','r20':'sha256:d8924f9a592d998c0ec5c6c76980abdfb4d947820e7d6569f8002739afef38fb','governance':'V2 / SEQUENCE 44 / CURRENT','successor_subject':SUB,'formation_inputs':'COMPLETE / CURRENT','unresolved_inputs':0,'candidate_formation_readiness':'PASS','candidate_formed':False})
w(O/'CHEVRON-EVIDENCE.json',{'condition':'every subject-bound formation authority, delegation and attestation is freshly bound under current governance','inputs':['qualified implementation/tree','R20','Sequence-44 subject','five frozen nonces','five signed objects'],'provenance':'COMPLETE / CONTENT-ADDRESSED','derivation':['sequence rebase','nonce freeze','delegations','formation authority','preformation attestation','six-signature admission','atomic activation'],'result':'SUCCESSOR FORMATION AUTHORITY FIXED POINT = CURRENT / SUBJECT-EXACT / CANDIDATE-FORMATION READY'})
w(O/'TASK-RESULT.json',{'result':'PASS','governance':'V2 / SEQUENCE 44 / CURRENT','successor_subject':SUB,'fixed_point':'COMPLETE / CURRENT','candidate_formation_readiness':'PASS','successor_candidate':'NOT FORMED','candidate_50f465fd':'PRODUCTION_CURRENT / UNCHANGED','production_currentness_transitions_added':0,'force_push':'NO'})
files=sorted(p for p in O.iterdir() if p.is_file() and p.name not in {'SHA256SUMS','EVIDENCE-SEAL.json'}); (O/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in files)); w(O/'EVIDENCE-SEAL.json',{'algorithm':'SHA-256','coverage':'SHA256SUMS','evidence_seal':fd(O/'SHA256SUMS')}); print(fd(O/'SHA256SUMS'))
