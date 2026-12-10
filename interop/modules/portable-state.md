# Portable entities, inventory and provenance

**Lifecycle** Candidate Standard  
**Module key** `portable-state`  
**Revision** `0.1.0-candidate.1`  
**Profile** `network`  
**Dependencies** [world-identity](world-identity.md), [authority](authority.md)

## Proposed contract

Use namespaced entity/type IDs, format revision, content identity, issuer, rights and provenance. Declare import mapping and preservation rules. Destination chooses recognized types and policy. Define media references, licensing metadata and extension bounds.

## Data exchanged

- entity ID and type
- issuer
- representation digest
- rights
- lineage and import mapping

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Round-trip a supported item and avatar across two implementations. Preserve identity and origin. Refuse unknown required semantics and invalid issuer.

## Contribution entry point

World authors: specify the smallest avatar/item vocabulary and a custom-type example.
