# Inter-world asset and state transfer

**Lifecycle** Candidate Standard  
**Module key** `transfer`  
**Revision** `0.1.0-candidate.1`  
**Profile** `network`  
**Dependencies** [portable-state](portable-state.md), [portal](portal.md), [evidence](evidence.md)

## Proposed contract

Bind source and destination, transfer ID, exact payload and source disposition. Declare exclusivity model, lock/commit/release states, finality, timeout and reconciliation. Receiver applies each accepted transfer once. Ambiguous completion enters reconciliation before release.

## Data exchanged

- transfer ID
- source and recipient
- payload digest
- disposition
- epoch and state
- evidence references

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Inject retry, duplicate, timeout and restart at each transition. Prove exclusive assets cannot exist at both ends and ambiguous acknowledgements never create duplicates.

## Contribution entry point

Transfer authors: deliver simulator and failure matrix before selecting any production rail.
