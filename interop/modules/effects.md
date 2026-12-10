# External observations and effect reconciliation

**Lifecycle** Candidate Standard  
**Module key** `effects`  
**Revision** `0.1.0-candidate.1`  
**Profile** `adapter`  
**Dependencies** [commands](commands.md), [authority](authority.md)

## Proposed contract

Type observations separately from effect intents and confirmations. Bind external source, immutable evidence, target scope and unique effect ID. Record determinism inputs explicitly and reconcile ambiguous effects before dispatching again.

## Data exchanged

- intent or observation ID
- source or target
- evidence digest
- scope and ordering
- reconciliation status

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Offline replay uses recorded inputs and dispatches zero effects. Duplicate observations and ambiguous adapter delivery yield one recorded outcome or a pending reconciliation.

## Contribution entry point

Adapter authors: define synthetic observer and effect fixtures.
