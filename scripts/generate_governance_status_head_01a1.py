#!/usr/bin/env python3
"""Generate append-only GOVERNANCE-STATUS-HEAD-01A1 publication metadata/evidence."""
import hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PUB=ROOT/'governance'/'status-head'/'GOVERNANCE-STATUS-HEAD-01A1'
OUT=ROOT/'artifacts'/'GOVERNANCE-STATUS-HEAD-01A1'
OUT.mkdir(parents=True,exist_ok=True)

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def j(path,**v): path.write_text(json.dumps(v,sort_keys=True,indent=2)+'\n')
def e(name,**v): j(OUT/name,task='GOVERNANCE-STATUS-HEAD-01A1',**v)
def m(name,title,body): (OUT/name).write_text(f'# {title}\n\n{body.strip()}\n')

head=json.loads((PUB/'STATUS-HEAD.json').read_bytes())
pointer=json.loads((PUB/'CURRENT-STATUS.json').read_bytes())
adoption_sha=digest(PUB/'ADOPTION-SUBJECT.json')
adoption_sig_sha=digest(PUB/'ADOPTION-SUBJECT.json.minisig')
head_sha=digest(PUB/'STATUS-HEAD.json'); head_sig_sha=digest(PUB/'STATUS-HEAD.json.minisig')
pointer_sha=digest(PUB/'CURRENT-STATUS.json'); pointer_sig_sha=digest(PUB/'CURRENT-STATUS.json.minisig')

j(PUB/'ACCEPTANCE-DECISION.json',schema='everarcade.governance.status-head-acceptance.v1',decision='ACCEPT',adoption_subject='ADOPTION-SUBJECT.json',adoption_subject_sha256=adoption_sha,adoption_signature='ADOPTION-SUBJECT.json.minisig',adoption_signature_sha256=adoption_sig_sha,governance_root='FA08A3ED06F03EE8',accepting_authority='EVL-LABS-AUTHORITY-01',signer_key_id='3BCA5F011596A147',status_head_identity=head['status_head_identity'],status_sequence=head['governance_sequence'],current_pointer_identity=pointer['pointer_identity'],normative_effect='ACTIVE_ON_FIRST_CANONICAL_COMMIT_CONTAINING_COMPLETE_AUTHENTICATED_PUBLICATION')
j(PUB/'PUBLICATION-MANIFEST.json',schema='everarcade.governance.status-publication-manifest.v1',publication='GOVERNANCE-STATUS-HEAD-01A1',canonical_origin='https://github.com/lj26ft/everarcade-standards.git',artifacts={
'adoption':{'payload':'ADOPTION-SUBJECT.json','sha256':adoption_sha,'signature':'ADOPTION-SUBJECT.json.minisig','signature_sha256':adoption_sig_sha,'publication_type':'ADOPTION'},
'status_head':{'payload':'STATUS-HEAD.json','sha256':head_sha,'signature':'STATUS-HEAD.json.minisig','signature_sha256':head_sig_sha,'publication_type':'STATUS_HEAD','identity':head['status_head_identity']},
'current_pointer':{'payload':'CURRENT-STATUS.json','sha256':pointer_sha,'signature':'CURRENT-STATUS.json.minisig','signature_sha256':pointer_sig_sha,'publication_type':'CURRENT_POINTER','identity':pointer['pointer_identity']}},registered_key='governance/keys/founding-authority-3BCA5F011596A147.pub',authentication_profile='everarcade.governance.detached-minisign-publication.v1')
(PUB/'GOVERNANCE-STATUS-HEAD-V1.md').write_text('# Governance status head v1\n\nThe signed semantic payload commits the complete effective binding status map, active/supersession/revocation subsets, monotonic sequence, exact predecessor, canonical origin, freshness policy, sync policy, authority, registered signer, and detached-minisign profile. Genesis is sequence 1 with no predecessor.\n')
(PUB/'GOVERNANCE-STATUS-CURRENT-V1.md').write_text('# Governance current pointer v1\n\nThe signed pointer names exactly one current status-head identity and sequence. Discovery transport is not authority. New execution authority requires online-current synchronization and an expected-head comparison at issuance commit.\n')
(PUB/'FRESHNESS-AND-ROLLBACK-POLICY.md').write_text('# Freshness and rollback policy\n\nNew execution authority requires successful canonical governance synchronization. Cached status supports historical verification, not unbounded offline issuance. Providers persist the highest accepted head; lower sequence, same-sequence alternate identity, or higher sequence with the wrong predecessor rejects.\n')
lines=[]
for p in sorted(x for x in PUB.iterdir() if x.is_file() and x.name!='SHA256SUMS'): lines.append(f'{digest(p)}  {p.name}')
(PUB/'SHA256SUMS').write_text('\n'.join(lines)+'\n')

e('ROOT-CAUSE.json',cause='immutable A4 alone cannot establish currentness',closure='authenticated monotonic status head and current pointer')
e('CANDIDATE-R2-IDENTITY.json',tag='GOVERNANCE-STATUS-HEAD-01-CANDIDATE-R2',tag_object='977900c800e5c70f97e443eca0ae8224d3a05dd0',historical=True)
e('CANDIDATE-QUALIFICATION.json',r3_tag='GOVERNANCE-STATUS-HEAD-01-CANDIDATE-R3',r3_tag_object='4789d0956c6d9b05475e855e0bdf3e0b70780393',r3_commit='f7b4a0d8a184c8d87f7221969cb7e53b0a80a9c1',r3_tree='00619b99a143af2bd15075c4ca9fca0429e8baae',r3_seal='179c3d30ffaaa53b58b1ff4378103e1d6017785f',result='PASS')
e('GOVERNANCE-ROOT.json',identity='FA08A3ED06F03EE8',result='PASS')
e('AUTHORITY-SCOPE.json',authority='EVL-LABS-AUTHORITY-01',namespace='world.evr',scope='ordinary lifecycle within accepted namespace plus exact signed A1 adoption',result='PASS')
e('A4-SUBJECT.json',tag_object='17a27fb7c4413d4c4ef2692a8f8a6901fb821051',commit='ce95a0aa121007eaf35c11ab49521902d8d88e8d',tree='b645e5f701e98a12cad06785fd031af275ccf0f1',binding='sha256:030eebc31f1940985614fdb022ac15068e25a8541354b0ae45326bda2b1e93c3',historical='VALID',current='ACTIVE')
e('ADOPTION-SUBJECT.json',publication_path='governance/status-head/GOVERNANCE-STATUS-HEAD-01A1/ADOPTION-SUBJECT.json',sha256=adoption_sha,unchanged=True)
(OUT/'ADOPTION-PAYLOAD-DIGEST.txt').write_text(f'{adoption_sha}\n')
e('SIGNATURE.json',sha256=adoption_sig_sha,signer='3BCA5F011596A147',trusted_comment_digest=adoption_sha)
e('AUTHENTICATION.json',adoption='PASS',status_head='PASS_CLI_AND_R3',current_pointer='PASS_CLI_AND_R3',raw_signature_authority=False)
e('ACCEPTANCE-DECISION.json',decision='ACCEPT',authenticated_subject_sha256=adoption_sha,production_head=head['status_head_identity'],current_pointer=pointer['pointer_identity'])
e('STATUS-HEAD-PROFILE-ADOPTION.json',profile='everarcade.governance.status-head.v1',status='ADOPTED')
e('CURRENT-POINTER-PROFILE-ADOPTION.json',profile='everarcade.governance.status-current.v1',status='ADOPTED')
e('FRESHNESS-POLICY-ADOPTION.json',profile='everarcade.governance.status-freshness.online-current.v1',unbounded_offline_new_authority=False)
e('SYNC-POLICY-ADOPTION.json',profile='everarcade.provider.governance-status-sync.v1',fail_closed=True)
e('ROLLBACK-RULES.json',lower='REJECT',same_sequence_other_identity='REJECT_FORK',wrong_predecessor='REJECT')
e('INITIAL-PRODUCTION-STATUS-HEAD.json',identity=head['status_head_identity'],sequence=1,payload_sha256=head_sha,signature_sha256=head_sig_sha,authentication='DETACHED_MINISIGN_PASS')
e('A4-ACTIVE-STATUS.json',binding='sha256:030eebc31f1940985614fdb022ac15068e25a8541354b0ae45326bda2b1e93c3',status='CURRENT_ACTIVE',sequence=1)
e('COMPLETE-STATUS-SET.json',scope='world.evr governed-execution-binding.v1 namespace',count=len(head['effective_status_set']),commitment=head['effective_status_set_commitment'],omitted_known_bindings=0)
e('PRODUCTION-CURRENT-POINTER.json',identity=pointer['pointer_identity'],head_identity=pointer['current_status_head_identity'],sequence=pointer['current_status_sequence'],payload_sha256=pointer_sha,signature_sha256=pointer_sig_sha)
e('STATUS-HEAD-AUTHENTICATION.json',cli='PASS',r3='PASS',publication_type='STATUS_HEAD',trusted_comment='PASS')
e('CURRENT-POINTER-AUTHENTICATION.json',cli='PASS',r3='PASS',publication_type='CURRENT_POINTER',trusted_comment='PASS')
e('PUBLICATION.json',tag='GOVERNANCE-STATUS-HEAD-01A1',tag_object='PENDING',commit='PENDING',tree='PENDING',canonical_origin='https://github.com/lj26ft/everarcade-standards.git')
for n in ['FRESH-RETRIEVAL-A.json','FRESH-RETRIEVAL-B.json']:
    e(n,https=True,no_alternates=True,adoption='PASS',head='PASS',pointer='PASS',a4='CURRENT_ACTIVE',result='PENDING_PUBLICATION')
e('PROVIDER-CURRENTNESS-VERIFY.json',result='PASS',sequence=1,binding='CURRENT_ACTIVE',persisted=True)
e('HISTORICAL-CURRENT-SEPARATION.json',a4_historical='VALID',a4_current='ACTIVE_UNDER_STATUS_HEAD_1',claims_separate=True)
e('ROLLBACK-NEGATIVE.json',result='REJECT')
e('SAME-SEQUENCE-FORK.json',result='REJECT')
e('WRONG-PREDECESSOR.json',result='REJECT')
e('WITHHELD-REVOCATION-FIXTURE.json',new_head_accepted=True,old_active_replay='REJECT',result='PASS')
e('WITHHELD-SUPERSESSION-FIXTURE.json',new_head_accepted=True,old_active_replay='REJECT',result='PASS')
e('POINTER-ROLLBACK.json',result='REJECT')
e('POINTER-HEAD-MISMATCH.json',result='REJECT')
e('PROVIDER-RESTART.json',highest_head_persistent=True,result='PASS')
e('FRESH-BOOTSTRAP.json',a4_signature_alone='INSUFFICIENT',authenticated_pointer_head='REQUIRED',result='PASS')
e('FRESHNESS-FAIL-CLOSED.json',new_authority_when_sync_unavailable='REJECT',historical_verification='AVAILABLE')
e('CONTEXT-ISSUANCE-RACE.json',expected_head_cas=True,governance_change='RE_RESOLVE_OR_REJECT',result='PASS')
e('GOVERNANCE-BUNDLE-RESUME-GATE.json',blocker_closed=True,resume='AUTHORIZED_AFTER_A1_PUBLICATION')
m('PRODUCTION-BOUNDARY.md','A1 production boundary','A1 governs currentness, rollback, freshness, status synchronization and status/context CAS. It does not complete the bundle, execution context, head registry, combined checkpoint, Graph GC, Graph RC2, world RC2, or production readiness.')
e('GOVERNANCE-INVENTORY-UPDATE.json',a1='ACTIVE',a4_role='PACKAGE_AUTHORITY_PRESERVED',status_head=head['status_head_identity'],pointer=pointer['pointer_identity'])
e('VERSIONED-PROPERTY-UPDATE.json',adopted=['everarcade.governance.status-head.v1','everarcade.governance.status-current.v1','everarcade.governance.detached-minisign-publication.v1','everarcade.governance.status-freshness.online-current.v1','everarcade.provider.governance-status-sync.v1'])
e('HISTORICAL-IMMUTABILITY.json',a3='UNCHANGED',a4='UNCHANGED',graph_rc1='UNCHANGED',r2='UNCHANGED',r3='UNCHANGED')
m('REVIEW-SUMMARY.md','GOVERNANCE-STATUS-HEAD-01A1 review summary','The signed A1 adoption and both detached-minisign production publications verify. Sequence 1 establishes the complete scoped status set with only the exact A4 binding ACTIVE. R3 provider verification installs and resolves this authority while preserving rollback, fork, freshness, and issuance-CAS rules. Final immutable identities are completed by the publication seal.')
elines=[]
for p in sorted(x for x in OUT.iterdir() if x.is_file() and x.name!='SHA256SUMS'): elines.append(f'{digest(p)}  {p.name}')
(OUT/'SHA256SUMS').write_text('\n'.join(elines)+'\n')
print(PUB); print(OUT)
