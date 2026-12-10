# Measurements and dataset export

**Lifecycle** Candidate Standard  
**Module key** `model-observation`  
**Revision** `0.1.0-candidate.1`  
**Dependencies** [model-run](model-run.md), [evidence](evidence.md)

## Proposed contract

Declare observable names, units, sampling clock and frequency, aggregation, uncertainty and missing-data handling. Bind exported rows to run and measurement definition. Keep measurement effects explicit if they alter model state.

## Evidence needed

Independent analysis tools reproduce summary values from the same exported data. Detect missing and duplicated samples.

## Contribution

Submit a minimal fixture with a versioned declaration, an expected result, and a refusal or incomplete-evidence case. Use the shared [contributor workflow](../README.md#contributor-workflow).
