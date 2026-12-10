# Settlement and treasury boundaries

**Lifecycle** Candidate Standard  
**Module key** `settlement`  
**Revision** `0.1.0-candidate.1`  
**Profile** `commercial`  
**Dependencies** [effects](effects.md), [authority](authority.md)

## Proposed contract

Represent intent, approval, submission, finality and reconciled outcome separately. Bind network, asset issuer, integer quantity rules, destination and transaction evidence. Establish custody and signing roles outside replay, with fee, partial payment and failure semantics.

## Data exchanged

- intent ID
- network and asset
- amount and destination
- approval reference
- external transaction and finality

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Reject wrong network, issuer, destination and partial-payment mismatch. Reconcile duplicate and pending confirmations against an offline ledger fixture.

## Contribution entry point

XRPL authors: specify a settlement observation profile. Custody and vault policies require separate decisions and evidence.
