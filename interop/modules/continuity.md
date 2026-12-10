# Archives, operator succession and migration

**Lifecycle** Candidate Standard  
**Module key** `continuity`  
**Revision** `0.1.0-candidate.1`  
**Profile** `adapter`  
**Dependencies** [hosting](hosting.md), [evidence](evidence.md)

## Proposed contract

Export artifact lineage, state checkpoint, journal span, authority lineage and restore prerequisites with integrity manifest. Bind cutover epoch, continuity proof and active writer. Detect stale history and split writers. Identify rollback boundary and authority for resumption.

## Data exchanged

- world and artifact
- checkpoint and journal range
- manifest digest
- authority lineage
- cutover epoch

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Restore on a second provider, replay across cutover, reject a missing prefix, stale writer and mismatched authority history.

## Contribution entry point

Continuum and archive authors: deliver independently restorable export fixture and cutover transcript.
