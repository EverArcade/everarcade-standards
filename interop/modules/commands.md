# Commands, events and receipts

**Lifecycle** Candidate Standard  
**Module key** `commands`  
**Revision** `0.1.0-candidate.1`  
**Profile** `core`  
**Dependencies** [world-package](world-package.md), [world-identity](world-identity.md)

## Proposed contract

Bind command ID, world, revision, actor or authorized grant, typed payload and ordered position. External inputs enter through authenticated adapters as recorded data. Separate acknowledgement, committed outcome and refusal. Define idempotency scope and per-world ordering.

## Data exchanged

- world and revision
- command ID
- actor/grant reference
- payload type
- journal position
- receipt outcome

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Replay accepted and rejected traces. Duplicate retry returns prior result. Reused key with changed payload is refused.

## Contribution entry point

Runtime adapter authors: map candidate inputs, journals and receipts before fixing field names.
