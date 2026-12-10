# Authority, delegation and signature agility

**Lifecycle** Candidate Standard  
**Module key** `authority`  
**Revision** `0.1.0-candidate.1`  
**Profile** `core`  
**Dependencies** [world-identity](world-identity.md)

## Proposed contract

Bind purpose, audience, world, revision or epoch, replay context and signed object. Resolve role policy, threshold, key validity, rotation, revocation and historical verification. Pin allowed algorithms and policy versions. Upgrade policy specifies downgrade rules and historical verification across rotation.

## Data exchanged

- key and algorithm IDs
- key epoch
- purpose and audience
- signed digest
- policy and threshold

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Reject wrong purpose, revoked key and downgrade. Reproduce old verification after rotation. Future hybrid or PQ profiles need separate interoperability evidence.

## Contribution entry point

Trust authors: draft signing transcript and rotation vectors. Keep PQ algorithm selection open.
