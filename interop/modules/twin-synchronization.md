# Digital twin synchronization

**Lifecycle** Candidate Standard  
**Module key** `twin-synchronization`  
**Revision** `0.1.0-candidate.1`  
**Dependencies** [World identity](world-identity.md), [Model state](model-state.md), [External observations](effects.md), [Replay evidence](evidence.md)

## Proposed contract

Bind the twin and model revision to a stable source-system identifier and a versioned mapping of source channels to model variables and units. Each observation carries source, channel, event identity, observation time, ingestion time, evidence reference and quality. The mapping declares ordering, duplicate handling, allowed lateness, freshness limits and behavior for missing or invalid observations. Record any clock or watermark inputs that affect the outcome so replay can reproduce the same freshness status.

Expose observed, simulated and commanded state as distinct records. A prediction carries its model and input checkpoint. A command carries its authorization and effect intent. A command acknowledgement records delivery or execution status. A subsequent observation establishes the measured result.

Record corrections as new inputs referencing the observation they supersede. Preserve the prior history and declare whether the correction triggers recomputation, a new branch, or a forward-only adjustment. Bind checkpoints to the mapping version, observation range, unresolved gaps and resulting commitments. Label a twin state stale or incomplete when policy requires it.

## Evidence needed

Reproduce the same state, observation watermark and freshness transitions offline. Reject a wrong-system or wrong-unit record, process duplicate and late events according to policy, and show a corrected measurement without losing the original lineage. Demonstrate that a prediction or command cannot advance the observed-state watermark.

## Contribution

Build the [sensor replay pilot](../pilots.md#sensor-replay) and use its trace to propose the wire binding and clock policy.
