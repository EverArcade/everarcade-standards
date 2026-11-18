# ALIFE Example Fixture Plan

Fixtures are **design cases**, not executable tests. No PASS claim is made.

| ID | Profile | Input | Expected |
|---|---|---|---|
| F-01 | Vivarium | Agent created, observed, acted and terminated in logical-time order | Accept |
| F-02 | Vivarium | Action after terminal event | Reject |
| F-03 | Ecology | Resource transfer with conserved balance | Accept |
| F-04 | Ecology | Lineage cycle | Reject |
| F-05 | Adaptation | Pinned homeostatic rule and memory update | Accept |
| F-06 | Biology | Coupled variables with incompatible units | Reject |
| F-07 | Twin | Measurement admitted then prediction committed before outcome | Accept |
| F-08 | Twin | Prediction timestamp after outcome disclosure | Reject prospective claim |
| F-09 | Evidence | Registered hypothesis, controls, negative results and review status | Accept |
| F-10 | Validation | Training metric presented as held-out validation | Reject credibility claim |
| F-11 | Privacy | Raw sensitive measurement in publicly exportable receipt | Reject |
| F-12 | Portability | Checkpoint refers to unavailable component digest | Reject qualified continuity |

Fixture implementation must specify canonical serialization, expected error codes, schema version, trust assumptions and execution mode before it can be scored.
