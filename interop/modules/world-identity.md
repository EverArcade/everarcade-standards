# World identity and revisions

**Lifecycle** Candidate Standard  
**Module key** `world-identity`  
**Revision** `0.1.0-candidate.1`  
**Profile** `core`  
**Dependencies** [world-package](world-package.md)

## Proposed contract

Separate stable world ID, immutable artifact revision and deployment instance. Bind update authority and predecessor revision. A fork receives its own ID and can publish a lineage reference.

## Data exchanged

- world ID
- revision digest
- predecessor
- deployment ID
- controller statement

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Verify an authorized upgrade and a fork. Reject an unauthorized revision, conflicting aliases and cross-world substitution.

## Contribution entry point

Registry authors: propose ID ownership, transfer and namespace rules.
