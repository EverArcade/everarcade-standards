# ALIFE-05 — Biological Digital Twins and Assimilation

> **Lifecycle: Proposal / non-normative working draft.** These SHALL statements are candidate requirements only; no standard is adopted or independently verified. 2026-11-18.

## Scope

This draft specifies a domain-level conformance surface for world.evr-compatible research artifacts. It does not require modifications to R3 or claim the underlying runtime is qualified.

## Candidate normative requirements

A twin SHALL identify its modeled instance or permitted pseudonymous binding, distinguish measured from inferred state, order assimilation events, and commit predictions before outcomes are revealed.

An implementation claiming this profile SHALL publish the exact schema version, artifact and component digests, admitted-input order, trust assumptions, replay mode, and deviations. A verifier SHALL report **NOT_TESTED** rather than PASS when evidence is absent.

## Proposed record fields

- `twin_id`
- `physical_instance_binding`
- `measurement_ref`
- `source_time`
- `admission_time`
- `assimilation_rule`
- `model_digest`
- `prediction_ref`

Field types, mandatory subsets, canonical serialization and allowed extensions remain open for Standards Owner and implementer review. The proposed shared JSON schema is illustrative and must not be mistaken for runtime-native validation.

## Minimum conformance tests

1. **Positive:** valid fixture with complete version pins, ordered events and expected verification mode.
2. **Negative:** Backdated observation; post-outcome prediction labeled prospective; silent sensor replay.
3. **Continuity:** checkpoint and restore retain committed history and model identity, or report a defined unsupported mode.
4. **Evidence:** distinguish computational trace verification, empirical model validation and reviewer independence.

## Dependencies and boundaries

Depends on ALIFE-06 evidence records and ALIFE-08 governance; references EVR-01–01D only where their actual interfaces support the claim. All clinical or human-subject use is outside the initial experimental profile. R3 remains independently scoped and highest priority.

## Open decisions

Finalize field semantics, threat model, conformance level, canonical encoding, fixtures, reviewer criteria, and licensing. No production or certification status is granted.
