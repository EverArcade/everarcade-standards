# Discovery, registry and endpoints

**Lifecycle** Candidate Standard  
**Module key** `discovery`  
**Revision** `0.1.0-candidate.1`  
**Profile** `network`  
**Dependencies** [profiles](profiles.md), [authority](authority.md)

## Proposed contract

Publish signed world descriptors, compatible revisions, gateways, profiles and endpoint expiry. Treat search rank and hosted registry as replaceable. Bind verified claims to referenced evidence.

## Data exchanged

- world and revision
- profile list
- endpoint and expiry
- signature
- evidence references

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Two registries resolve the same signed descriptor. Reject stale or tampered endpoints. Surface unavailable worlds explicitly.

## Contribution entry point

Registry and portal authors: build portable descriptor and import fixture.
