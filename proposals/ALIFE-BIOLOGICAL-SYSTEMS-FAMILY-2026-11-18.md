# EverArcade ALife & Biological Systems Standards — Family Proposal

**Status:** Proposal / discussion draft — NOT an adopted or implemented standard  
**Date:** 2026-11-18  
**Proposed identifiers:** ALIFE-01 through ALIFE-08 (subject to Standards Owner allocation)  
**Scope:** Vivarium, persistent artificial life, reproducible scientific simulations, and biological digital twins  
**Relationship:** Additive to EVR-01–01D; no changes to their lifecycle, guarantees, or independent review.

## 1. Purpose and boundary

Establish interoperable, implementation-neutral requirements for persistent artificial-life systems and scientifically investigable biological simulations, built on verifiable computational histories. The goal is to support entertainment *and* reproducible research, without equating a convincing simulation with empirical biological validity.

The uploaded *EverArcade Biological Digital Twin Vertical* (2026-11-18) motivates instance-specific models, continuing assimilation of measurements, explicit causal/physical constraints, and testable predictions with quantified uncertainty. Its runtime readiness claims are architectural assertions requiring independent evidence, not acceptance criteria already satisfied.

The Vivarium direction contributes agent identity, lifecycle, committed time, environmental pressure, actions and authority, lineage, memory, homeostasis, adaptation, replay inputs, checkpoints, and explicit limits of determinism. The #113 research design contributes hypotheses, provenance, sandboxed experiments, content-addressed artifacts including negative results, blind review, reproducibility status, and human sign-off.

## 2. Proposed standards family

| ID | Working title | Required subject matter |
| --- | --- | --- |
| ALIFE-01 | Life, Agency & Lifecycle | Entity identifiers; birth/death or activation/deactivation; observations; actions; authority; committed time; durable state |
| ALIFE-02 | Ecology, Populations & Evolution | Resources; environments; population membership; selection pressures; reproduction; lineage; interventions; metrics |
| ALIFE-03 | Adaptation, Homeostasis & Cognition | Internal variables; drives; learning; memory; recurrent dynamics; bounded claims about cognition |
| ALIFE-04 | Multi-Scale Biological Models | Versioned biological state; cell-to-population scale contracts; mechanistic and learned modules; physical constraints |
| ALIFE-05 | Biological Digital Twins & Assimilation | Instance binding; typed observations; source timestamps; ordering; updates; prediction-before-outcome; model migration |
| ALIFE-06 | Scientific Experiments & Evidence | Registered hypotheses; controls; experimental protocol; negative results; provenance; blind review; human sign-off |
| ALIFE-07 | Uncertainty, Validation & Credibility | Ensembles/distributions; calibration; prospective evaluation; context of use; limitations; drift; independent validation |
| ALIFE-08 | Governance, Privacy & Portability | Capability admission; data rights; minimization; retention; revocation; version pins; cross-host continuity; audit access |

These are *working* IDs, not reserved identifiers. Each standard requires its own scope, normative terms, schemas, conformance profiles, positive and negative fixtures, threat/limitations model, and independent review before promotion.

## 3. Common evidence contract (proposal)

A conforming scientific experiment or twin **SHALL** declare:
1. An artifact identity, exact model/component versions, runtime profile, and applicable conformance profile.
2. Initial conditions, admitted input ordering, time semantics, seeds/randomness policy, and external-data dependencies.
3. Observation provenance and separation of measurements, inferred state, simulated outputs, and interventions.
4. A replay/evidence mode: **deterministic recomputation**, **recorded-output trace verification**, or **non-reproducible**. Never silently substitute one for another.
5. Hypothesis or intended question, protocol, outcome metrics, counterexamples and negative results where applicable.
6. A clear status for computational verification versus scientific validation, plus applicability domain and known limitations.
7. Authority, consent/legal basis where applicable, access control, data retention, and sensitive-data redaction rules.

Hashes and receipts prove integrity and trace consistency only within their declared trust assumptions; they do not prove a model is biologically correct, clinically safe, or causally identified.

## 4. Domain profiles

- **ALIFE-VIVARIUM-EXPERIMENTAL:** Persistent simulated agents, resources, environmental pressure, lineage, checkpoints, counterfactual runs and independently reproducible traces.
- **ALIFE-BIO-PROCESS-RESEARCH:** A bounded nonclinical process model (e.g., pharmacokinetic toy model), typed observations, pinned solver, deterministic assimilation, prediction logs, uncertainty and held-out outcomes.
- **ALIFE-BIO-MULTISCALE-RESEARCH:** Scale coupling and constraints with explicitly characterized numerical stability, approximation, uncertainty and validation.
- **ALIFE-BIO-CLINICAL:** Reserved for future assessment; **no clinical conformance, diagnostic or treatment claims** implied.

## 5. Draft acceptance fixtures

| Fixture | Expected assessment |
| --- | --- |
| Same package, admitted events, model versions and deterministic profile on two hosts | Identical canonical state roots, or documented failure |
| Changed model component digest | Distinct version identity; historical predictions remain pinned |
| Missing or reordered sensor batch | Reject, quarantine, or explicitly record divergence; never silently rewrite history |
| Prediction submitted after outcome becomes visible | Invalid prospective-evidence claim |
| Uncertainty ensemble with pinned random stream | Reproducible distribution state and calibration evaluation |
| Invalid biological constraint or unstable numerical solver | Explicit failure with provenance; no silent pass |
| Withheld negative experiment result | Evidence-completeness failure when declared required |
| Private measurement included in public receipt | Privacy conformance failure |
| Verified replay but unvalidated empirical model | Computational verification only; scientific credibility not established |

## 6. Relationship to world.evr and EVR

This family is a **domain-layer proposal**. It must map to actual world.evr package, input, receipt, checkpoint, state-root and verification interfaces, with an implementation-evidence matrix: implemented/tested, prototype, specified, blocked, or unknown. Do not assert that deterministic WASM, RustRigs, federation, portability, privacy controls, or biological assimilation are production-ready without verified evidence.

EVR-01–01D remain independent verification standards; this proposal neither alters their requirements nor grants any certificate. Scientific validation, independent computational review and clinical regulatory evaluation are separate processes.

## 7. Privacy and scientific integrity

Human or identifiable biological measurements require explicit access and retention policy, minimization, consent or other lawful basis, revocation handling, and review of cross-border transfers and reidentification risks. Content hashes of private data may themselves disclose information. Store protected data off public ledgers; use commitments and scoped access rather than publishing sensitive payloads. A reproducible history cannot justify retaining sensitive data indefinitely.

Model credibility requires independent validation appropriate to the declared context of use. A twin must not be marketed as a diagnostic, treatment, or regulatory-grade tool solely because it is replayable.

## 8. Roadmap and execution boundaries

- **Phase 0 — now, documentation-only:** Standards Owner review, naming and licensing decisions, glossary alignment, conformance matrices, schema drafts, and mapping to #113 research architecture.
- **Phase 1 — after qualified R3 successor:** Minimal Vivarium scientific vertical slice; deterministic history, lineage, environment and independent replay.
- **Phase 2:** Shared research evidence pipeline with registered hypotheses, negative results and blind review.
- **Phase 3:** Bounded nonclinical biological process twin, observation assimilation, uncertainty and prospective testing.
- **Phase 4+:** Multi-scale coupling, scientific interoperability, external research operators and optional Evernode deployment subject to qualification.

**Nonblocking constraint:** No R3 scope expansion, no R3 candidate modification, no restricted execution, no claim of independent certification, no new infrastructure commitment, and no diversion of launch-critical workers. R3 successor and the 2026-12-10 re-test window remain the priority.

## 9. Decisions requested from Standards Owner

1. Accept or revise family name and provisional ALIFE identifiers.
2. Confirm standards are implementation-neutral and domain-layer, not a second runtime.
3. Choose licensing only after IP, contributor and patent review; the existing repository has no established license.
4. Assign reviewers for ALife semantics, biological modeling, privacy, and scientific validation.
5. Decide the first fixture profile: Vivarium experimental versus a bounded biological process, with no production claim.
6. Approve a crosswalk to EVR-01–01D, #113, Vivarium and world.evr interfaces.

**Disposition:** Proposed for review only. No acceptance, certification, merge, or runtime authorization is implied.
