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

## Persisted audit checkpoint binding

This case family applies to profiles that reopen a signed, persisted audit checkpoint under a caller-supplied binding and verification key. Use isolated synthetic fixtures and independently addressable case IDs.

First verify that a copy of a valid checkpoint reopens with its original binding and verification key. For each row, start from a fresh copy of that checkpoint and vary only the indicated input.

| Case ID | Changed input | Required outcome |
| --- | --- | --- |
| `AUDIT-BIND-01` | Network | Refuse on checkpoint identity mismatch. |
| `AUDIT-BIND-02` | Account | Refuse on checkpoint identity mismatch. |
| `AUDIT-BIND-03` | Genesis ledger floor | Refuse on checkpoint identity mismatch. |
| `AUDIT-BIND-04` | Installation sequence | Refuse on checkpoint identity mismatch. |
| `AUDIT-BIND-05` | Hook identity | Refuse on checkpoint identity mismatch. |
| `AUDIT-BIND-06` | Namespace | Refuse on checkpoint identity mismatch. |
| `AUDIT-BIND-07` | Verification key | Refuse on signature verification failure. |

Each case MUST assert the expected refusal cause through an implementation-specific diagnostic or equivalent observable evidence. For rows 01–06, a diagnostic shared by identity and chain validation is sufficient only when the fixture controls establish that the signed chain is valid and unchanged. Unrelated failures such as storage or lock errors do not satisfy any row. No refusal may yield an accepted checkpoint or initialize a replacement audit root.

Record the outcome and evidence per case ID. A source review can establish what the test asserts. A conformance PASS requires an executed result tied to the implementation and fixture under review.

## Contribution entry point

Test authors: build shared vector format and independent runner. Cross-reference EVR ceremony outputs where applicable.
