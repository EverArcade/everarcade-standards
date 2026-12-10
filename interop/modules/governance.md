# Community flows and approvals

**Lifecycle** Candidate Standard  
**Module key** `governance`  
**Revision** `0.1.0-candidate.1`  
**Profile** `extension`  
**Dependencies** [commands](commands.md), [authority](authority.md), [effects](effects.md)

## Proposed contract

Declare versioned roles, initiation, approval thresholds, expiry, execution authority and receipt types. External voting stays authoritative in its own system. Handoff records can represent navigation and independently verified outcomes under declared trust.

## Data exchanged

- flow ID and version
- proposal digest
- roles
- approval evidence
- effect or outcome reference

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Replay proposal and approval trace, reject wrong role and stale approval, and forbid inferring a vote from navigation.

## Contribution entry point

Commons and DAO authors: publish workshop request to approval to settlement-intent example.
