# Provider placement and operations

**Lifecycle** Candidate Standard  
**Module key** `hosting`  
**Revision** `0.1.0-candidate.1`  
**Profile** `adapter`  
**Dependencies** [profiles](profiles.md), [discovery](discovery.md), [authority](authority.md)

## Proposed contract

Describe runtime and architecture support, resources, isolation expectations, storage and service identity. Bind deploy and health evidence to artifact digest and instance. Define lifecycle, operational status and reporting scope.

## Data exchanged

- provider and instance IDs
- artifact digest
- environment capabilities
- lifecycle status
- health evidence

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Deploy one artifact to two providers, verify identical runtime evidence and reject an incompatible provider or wrong artifact.

## Contribution entry point

Provider teams: map local/container and Evernode interfaces and demonstrate placement portability.
