#!/usr/bin/env python3
"""Read-only verification of the published world.evr rev9 attestation package."""
import hashlib
import json
import subprocess
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
G = Path('governance/integrated-successor')
C = 'world.evr-candidate:sha256:38b4ac8b157f4e015cd0dd5acf9780de13b80fed1ffe61e6aeece062d9d83cdb'
R = 'c6b25c45f58961457aea64da8712e7ac221c40586c881787f57ce5610209ad25'
A = G / 'release-attestations/sha256' / (R + '.json')
S = G / 'RELEASE-ATTESTATION-REV9-SELF-IDENTITY-SUCCESSOR-01/RELEASE-ATTESTATION-REV9-SUCCESSOR-SCHEMA.json'
P = G / 'CANDIDATE-38B4AC8B-RELEASE-ATTESTATION-REV9-01/CANDIDATE-38B4AC8B-RELEASE-ATTESTATION-REV9-SIGNATURE-PREIMAGE.bin'
SIG = Path(str(P) + '.minisig')
KEY = Path('governance/keys/founding-authority-3BCA5F011596A147.pub')
T = G / 'CANDIDATE-38B4AC8B-CANONICAL-PUBLICATION-TUPLE-01/CANDIDATE-38B4AC8B-CANONICAL-RELEASE-PUBLICATION-TUPLE.json'
Q = G / 'CANDIDATE-38B4AC8B-FULL-QUALIFICATION-01/SHA256SUMS'
CR = G / 'candidates/38b4ac8b157f4e015cd0dd5acf9780de13b80fed1ffe61e6aeece062d9d83cdb.json'
SC = G / 'strict-schema-self-identity-currentness/CURRENT.json'
AC = G / 'release-attestations/CURRENT.json'

def read(path): return (ROOT / path).read_bytes()
def sha(path): return 'sha256:' + hashlib.sha256(read(path)).hexdigest()
def obj(path): return json.loads(read(path))
def canonical(v): return (json.dumps(v, sort_keys=True, separators=(',', ':')) + '\n').encode()
def check(condition, message):
    if not condition: raise SystemExit('FAIL: ' + message)
    print('PASS:', message)
def sig_verify(path, sig, key):
    p = subprocess.run(['minisign', '-Vm', str(ROOT/path), '-x', str(ROOT/sig), '-p', str(ROOT/key)], capture_output=True, text=True)
    check(p.returncode == 0, 'Minisign ' + str(path) + ': ' + p.stdout.strip() + p.stderr.strip())

att = obj(A)
check(sha(A) == 'sha256:' + R, 'rev9 exact file digest')
check(att['candidate_id'] == C, 'rev9 exact candidate')
check(sha(S) == att['release_attestation_schema_digest'], 'rev9 schema digest')
Draft202012Validator(obj(S)).validate(att)
print('PASS: rev9 schema validation')
unsigned = dict(att); unsigned['signature'] = ''
check(read(P) == b'everarcade:production:release-attestation:rev9:v1\x00' + canonical(unsigned), 'canonical signed preimage bytes')
check(read(SIG).decode() == att['signature'], 'embedded and detached signature bytes')
sig_verify(P, SIG, KEY)
record = obj(CR)
check(record['candidate_id'] == C and record['artifact_digest'] == att['candidate_record_digest'], 'candidate record binding')
q = obj(G / 'CANDIDATE-38B4AC8B-FULL-QUALIFICATION-01/QUALIFICATION-VERDICT.json')
check(q['candidate'] == C and q['verdict'] == 'PASS' and q['status'] == 'QUALIFIED / NOT_PRODUCTION_CURRENT', 'published qualification binding')
check(sha(Q) == att['qualification_evidence_seal'], 'qualification checksum-seal binding')
check(sha(T) == att['canonical_publication_tuple_digest'], 'publication tuple binding')
for directory in (G / 'CANDIDATE-38B4AC8B-FULL-QUALIFICATION-01', G / 'release-attestations', G / 'strict-schema-self-identity-currentness'):
    result = subprocess.run(['sha256sum', '-c', 'SHA256SUMS'], cwd=ROOT/directory, capture_output=True, text=True)
    check(result.returncode == 0, 'complete checksum manifest ' + str(directory))
activation = G / 'RELEASE-ATTESTATION-REV9-SELF-IDENTITY-SUCCESSOR-01/SEQUENCE46-REV9-ACTIVATION-SIGNATURE-PREIMAGE.bin'
check(read(activation) == read(G / 'RELEASE-ATTESTATION-REV9-SELF-IDENTITY-SUCCESSOR-01/SEQUENCE46-REV9-ACTIVATION-PACKAGE.json'), 'Sequence 46 activation canonical bytes')
sig_verify(activation, Path(str(activation) + '.minisig'), Path('governance/keys/governance-root-FA08A3ED06F03EE8.pub'))
sc = obj(SC)
check(sc['governance'] == 'V2 / SEQUENCE 46' and sc['release_attestation_schema']['digest'] == sha(S), 'issuance-time Sequence 46 pointer')
for field in ('publication_reference_model', 'publication_tuple_contract', 'release_attestation_schema'):
    entry = sc[field]
    check(sha(Path(entry['path'])) == entry['digest'], 'Sequence 46 ' + field + ' target')
ac = obj(AC)
predecessor = '4502d06a5977f4bc94bd4163657f3d4290d2e95ab3d97b3d6846c4390b9011eb'
check(ac['attestation_digest'] == 'sha256:' + R and ac['predecessor_attestation_digest'] == 'sha256:' + predecessor, 'correct attestation predecessor pointer')
check(sha(G / 'release-attestations/sha256' / (predecessor + '.json')) == 'sha256:' + predecessor, 'predecessor attestation resolves')
content = {'candidate': C, 'commit': att['implementation_commit'], 'tree': att['implementation_tree'], 'qualification': att['qualification_evidence_seal'], 'publication_tuple': sha(T), 'governance_sequence': 46, 'schema_digest': sha(S)}
check('sha256:' + hashlib.sha256(canonical(content)).hexdigest() == att['release_content_commitment'], 'release-content commitment')
auth = obj(Path('governance/authority-registry/GOVERNANCE-AUTHORITY-REGISTRY-01A1/AUTHORITY-REGISTRATION-SUBJECT.json'))
check(auth['authority_id'] == att['release_attestation_signer_actor'] and auth['status'] == 'ACTIVE' and 'everarcade-standards' in auth['repository_scopes'] and 'world.evr' in auth['namespaces'] and 'ordinary_lifecycle_within_scope' in auth['powers'] and auth['public_key_id'] == att['release_attestation_signer_key_id'] and auth['public_key_sha256'] == sha(KEY) and auth['registration_identity'] == att['release_attestation_signer_authority_digest'], 'authority registration identity/key/scope')
sig_verify(Path('governance/authority-registry/GOVERNANCE-AUTHORITY-REGISTRY-01A1/AUTHORITY-REGISTRATION-SUBJECT.json'), Path('governance/authority-registry/GOVERNANCE-AUTHORITY-REGISTRY-01A1/AUTHORITY-REGISTRATION-SUBJECT.json.minisig'), Path('governance/keys/governance-root-FA08A3ED06F03EE8.pub'))
current = obj(Path('WORLD-EVR-V1-CURRENT-PRODUCTION-RELEASE.json'))
check(current['candidate'] == att['predecessor_production_identity'] and current['candidate'].startswith('world.evr-candidate:sha256:50f465fd'), '50f remains production current')
check(att['candidate_id'] != current['candidate'], '38b is not production current')
print('PASS: rev9 package independently verifies; no production promotion')
