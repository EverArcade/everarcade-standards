# Capabilities and compatibility profiles

**Lifecycle** Candidate Standard  
**Module key** `profiles`  
**Revision** `0.1.0-candidate.1`  
**Profile** `core`  
**Dependencies** [world-identity](world-identity.md)

## Proposed contract

Advertise exact supported versions, features and limits. Preserve world-specific mechanics under issuer-scoped extensions. Required unknown capabilities fail closed. Optional capabilities can be omitted only when the declared profile permits it.

## Data exchanged

- profile ID and version
- module versions
- required features
- limits
- extension IDs

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Resolve a shared version across independent consumers. Reject missing dependency, unsupported major and required unknown feature.

## Contribution entry point

SDK authors: implement resolver and machine-readable declarations.
