# ALIFE Candidate Conformance Matrix

**Status:** Planning matrix; all execution evidence NOT_TESTED unless linked to a verified artifact. A draft document is not an implementation.

| Standard | Proposed conformance claim | Positive evidence | Required negative case | Status |
|---|---|---|---|---|
| ALIFE-01 | Entity lifecycle and action admission | Ordered lifecycle replay | Terminal action / authority mismatch | NOT_TESTED |
| ALIFE-02 | Ecological ledger and lineage | Resource and ancestry replay | Resource imbalance / cycle | NOT_TESTED |
| ALIFE-03 | Homeostatic adaptation | Pinned state updates | Unversioned learning rule | NOT_TESTED |
| ALIFE-04 | Multi-scale model constraints | Units and solver replay | Unit mismatch / unstable solver | NOT_TESTED |
| ALIFE-05 | Twin assimilation and prospective predictions | Ordered measurement-to-state receipts | Backdated observation / outcome leakage | NOT_TESTED |
| ALIFE-06 | Research evidence and review | Registered protocol and negative outcomes | Hidden exclusion / reviewer conflict | NOT_TESTED |
| ALIFE-07 | Uncertainty and scientific validation | Calibration and held-out evaluation | Training leakage / unsupported claims | NOT_TESTED |
| ALIFE-08 | Governance, privacy and continuity | Scoped access and migration record | Unauthorized input / exposed private data | NOT_TESTED |

## Distinct outcomes

- **Computational verification:** Exact recorded execution or trace consistency under declared assumptions.
- **Scientific validation:** Empirical fit, generalization, calibration, limitations and applicability domain.
- **Independent review:** Reviewer identity, scope, independence, conflicts, evidence and findings.
- **Clinical/regulatory evaluation:** Separate, outside this experimental profile.

A PASS in one category SHALL NOT be represented as PASS in another. Fixture hashes, host/environment details and reviewer artifacts are required before any status change.
