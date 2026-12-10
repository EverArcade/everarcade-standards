# Client join, session and state sync

**Lifecycle** Candidate Standard  
**Module key** `session`  
**Revision** `0.1.0-candidate.1`  
**Profile** `network`  
**Dependencies** [discovery](discovery.md), [commands](commands.md)

## Proposed contract

Negotiate profile and resume cursor. Bind join token to deployment, world, audience and expiry. Define snapshots, ordered deltas, reconnect and backpressure. Renderers consume presentation data through adapters and authoritatively committed state through declared interfaces.

## Data exchanged

- deployment and audience
- session ID
- negotiated capabilities
- snapshot root
- resume cursor

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Two clients resume across a disconnect to the same verified state. Reject stale cursor, wrong audience and unsupported render capability where required.

## Contribution entry point

Three.js and SDK authors: build a minimal browser adapter with reconnect.
