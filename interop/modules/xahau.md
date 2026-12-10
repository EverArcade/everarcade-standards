# Xahau transitions and XRPL export adapter

**Lifecycle** Candidate Standard  
**Module key** `xahau`  
**Revision** `0.1.0-candidate.1`  
**Profile** `adapter`  
**Dependencies** [effects](effects.md), [evidence](evidence.md), [settlement](settlement.md)

## Proposed contract

Bind governed transition/checkpoint to receipt and network-scoped reference. Model each bridge direction as its own message lifecycle with independent finality and reconciliation. Bind message IDs to source and direction, and authenticate source evidence.

## Data exchanged

- direction and source network
- message ID
- transition or checkpoint
- source proof
- target result

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Synthetic round-trip and independent verification for each direction, including duplicate, missing observation and wrong network. Separate Testnet evidence from production readiness.

## Contribution entry point

Xahau authors: confirm available export contracts and pin upstream interface before drafting wire bindings.
