# Run plans, ensembles and resume

**Lifecycle** Draft proposal  
**Dependencies** [schedule](schedule.md), [model-state](model-state.md), [experiments](experiments.md)

## Proposed contract

Bind a run plan to conditions, replicates, seed allocation, parameter combinations, stopping conditions and outputs. Define checkpoint/resume identity and how resumed or failed trials are counted.

## Evidence needed

Run a parameter sweep on two hosts. Resume mid-run and reconcile completed, failed and missing replicates.

## Contribution

Submit a minimal fixture with a versioned declaration, an expected result, and a refusal or incomplete-evidence case. Use the shared [contributor workflow](../README.md#contributor-workflow).
