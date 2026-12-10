# World package and Factory

**Lifecycle** Draft proposal  
**Module key** `world-package`  
**Profile** `core`  
**Dependencies** Pinned world.evr v1 runtime contract

## Proposed contract

Bind package digest, runtime contract, entrypoint, content manifest, dependency lock and build provenance. Factory reports declared rules separately from enforcement evidence. Runtime-supported package semantics come from a pinned v1 contract.

## Data exchanged

- artifact digest
- runtime contract reference
- entrypoint
- content and dependency digests
- build evidence

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Clean offline rebuild produces identical bytes on two builders. Changed bytes, unsupported runtime and declared-only no-overdraw each produce distinct outcomes.

## Contribution entry point

World Factory authors: pin the candidate run/verify seam and ship a minimal world plus a rule enforcement fixture.
