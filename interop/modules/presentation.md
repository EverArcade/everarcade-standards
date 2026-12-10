# Client assets and presentation bindings

**Lifecycle** Candidate Standard  
**Module key** `presentation`  
**Revision** `0.1.0-candidate.1`  
**Profile** `extension`  
**Dependencies** [session](session.md), [portable-state](portable-state.md)

## Proposed contract

Bind presentation manifest, content digests, licenses, scale and coordinate conventions where shared. State which UI/action bindings carry authoritative intents. Let custom scenes, engines and mechanics use declared extensions.

## Data exchanged

- asset and scene digest
- coordinate system
- action mapping
- engine capabilities
- license

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Render common scene/entity data in two clients. Presentation changes leave the same committed outcomes for identical command traces.

## Contribution entry point

Renderer authors: offer Three.js sample bindings and an engine-independent trace.
