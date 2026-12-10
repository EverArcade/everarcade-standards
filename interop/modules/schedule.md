# Time, scheduling and randomness

**Lifecycle** Candidate Standard  
**Module key** `schedule`  
**Revision** `0.1.0-candidate.1`  
**Dependencies** [scenario](scenario.md), [commands](commands.md)

## Proposed contract

Declare simulation time, tick or event semantics, ordering of simultaneous events, randomness algorithm/version and seed derivation. Record real-time observations as explicit inputs when needed.

## Evidence needed

Replay equal-time events, seeded runs and pause/resume. Demonstrate stable outcomes across supported hosts.

## Contribution

Submit a minimal fixture with a versioned declaration, an expected result, and a refusal or incomplete-evidence case. Use the shared [contributor workflow](../README.md#contributor-workflow).
