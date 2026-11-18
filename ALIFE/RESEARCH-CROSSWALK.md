# Crosswalk: Vivarium, Scientific Research and Biological Digital Twins

**Status:** Architecture mapping, not implementation evidence.

| Shared capability | Vivarium research | Biological twin vertical | Standards |
|---|---|---|---|
| Stable identity and persistent state | Agent identity and lifecycle | Instance-specific model | 01, 05 |
| Time and committed history | Environmental events | Ordered measurements and interventions | 01, 05 |
| Adaptation | Homeostasis, learning, memory | Online parameter and latent-state updates | 03, 05 |
| Multi-scale state | Organism and population | Cell, organ, individual, population | 02, 04 |
| Experiment evidence | Hypothesis, controls, negative outcomes | Prospective predictions, observed outcomes | 06, 07 |
| Verification | Replayable experiment history | Auditable assimilation and prediction receipts | 06, 07 |
| Governance | Agent action authority | Sensitive measurement access and retention | 08 |

## Dependency map

ALIFE-01–03: initial Vivarium experimental profile.  
ALIFE-04–05: biological-domain specialization.  
ALIFE-06–08: shared evidence, validation and governance layers.

## Implementation maturity

Existing world.evr, RustRigs, research pipeline and Vivarium capabilities must each be separately evidenced. No readiness designation is inherited from the uploaded architecture proposal. The research lane remains subordinate to R3, and no changes to R3 acceptance criteria are authorized.

## Unresolved design decisions

- Canonical time, floating-point, solver and random-stream semantics
- Recorded-output versus deterministic-recomputation profiles
- Biological units, scale-coupling and measurement provenance
- Privacy-preserving commitments and data deletion boundaries
- Scientific credibility versus independent computational review
- Standards license, patent policy and contributor provenance
