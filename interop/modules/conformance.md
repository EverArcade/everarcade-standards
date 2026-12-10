# Conformance and certification claims

**Lifecycle** Candidate Standard  
**Module key** `conformance`  
**Revision** `0.1.0-candidate.1`  
**Profile** `core`  
**Dependencies** [profiles](profiles.md), [evidence](evidence.md), [authority](authority.md)

## Proposed contract

Bind module/profile versions, implementation and artifact digests, test suite revision, environment, run scope and evidence references. Report PASS, FAIL and NOT_RUN per requirement. Certification, when offered, also records issuer, scope, expiry and revocation.

## Data exchanged

- implementation identity
- profile versions
- suite digest
- case IDs and outcomes
- evidence and environment

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Reject claims with missing named evidence or mismatched artifact pins. Run cross-implementation vectors in both producer/consumer directions.

## Contribution entry point

Test authors: build shared vector format and independent runner. Cross-reference EVR ceremony outputs where applicable.
