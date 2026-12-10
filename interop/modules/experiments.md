# Reproducible simulations and experiments

**Lifecycle** Candidate Standard  
**Module key** `experiments`  
**Revision** `0.1.0-candidate.1`  
**Profile** `extension`  
**Dependencies** [evidence](evidence.md), [portable-state](portable-state.md)

## Proposed contract

Bind initial conditions, world revision, units, parameter schema, random seed policy, intervention schedule, outputs and replicates. Distinguish execution reproducibility from empirical validity. Require provenance for imported observations.

## Data exchanged

- run and parameter digests
- seed policy
- intervention sequence
- output schema
- evidence reference

These are semantic fields. Wire names, encodings and bindings are subject to review and conformance vectors.

## Evidence needed

Two independent runs produce matching committed outputs with fixed inputs. Changing intervention or units changes the bound identity or produces a refusal.

## Contribution entry point

Vivarium authors: deliver one parameter sweep and a replayable run record.
