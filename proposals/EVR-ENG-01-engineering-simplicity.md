# EVR-ENG-01 — Engineering Simplicity and Verified Refactoring
Status: Candidate proposal (non-normative until governance approval)
Version: 0.1.0
Date: 2026-11-19
Scope: EverArcade codebases, build tooling, adapters, verifiers, world runtimes and simulation engines
Source inspiration: PufferAI/PufferLib SKILL_ISSUES.md at tag 5.0 (adapted, not incorporated verbatim)

## 1. Purpose
Reduce incidental implementation complexity without degrading observable behavior, security, deterministic execution, interoperability, evidence integrity, or performance. Simplicity is a means, never an override of safety or conformance.

## 2. Conformance language
MUST, MUST NOT, SHOULD, and MAY are normative only once this candidate is ratified. Claiming a level requires evidence for every applicable MUST; exceptions require documented rationale, independent review, and explicit disposition.

## 3. Profiles
- ENG-CORE: general source maintainability and refactoring discipline.
- ENG-VERIFIED: ENG-CORE plus equivalence and regression evidence.
- ENG-CRITICAL: ENG-VERIFIED plus authority, determinism, evidence, and threat-boundary controls.
Profiles are cumulative. A project MUST identify its applicable profile and version.

## 4. ENG-CORE requirements
ENG-001: Every refactor MUST state the intended simplification, touched surfaces, and non-goals.
ENG-002: Authors SHOULD remove unnecessary nesting, duplicate branches, dead wrappers and single-use abstractions when doing so improves clarity. No fixed function-length/file-count target is required.
ENG-003: Authors MUST NOT remove input validation, bounds checks, error handling, or assertions solely to reduce line count. Assertions MUST NOT substitute for handling untrusted or recoverable errors.
ENG-004: Public APIs, persisted formats, external error contracts and observability MUST remain stable unless a separately approved change explicitly alters them.
ENG-005: Formatting MUST follow each repository's existing formatter and style; cosmetic churn SHOULD be separated from semantic edits.
ENG-006: Performance claims MUST identify workload, measurement method, environment, and baseline; absent measurements, report performance as unverified.

## 5. ENG-VERIFIED requirements
ENG-101: A proposed refactor MUST record baseline commit/digest, candidate commit/digest, toolchain identity and reproducible test commands.
ENG-102: Tests MUST cover success, failure, edge, and negative paths relevant to changed behavior. A passing suite alone MUST NOT be described as proof of universal equivalence.
ENG-103: Where deterministic outputs are in scope, byte-level golden fixtures and digest comparisons MUST be performed with identical inputs.
ENG-104: Compatibility checks MUST cover applicable schemas, serialization, artifact references and consumer expectations.
ENG-105: A reviewer MUST assess uncovered paths, test adequacy and any observed deviations. Deviations MUST be disclosed, not silently accepted.
ENG-106: Claims MUST be scoped to executed environments and recorded results; NOT_RUN, BLOCKED, and INCONCLUSIVE are distinct from PASS.

## 6. ENG-CRITICAL requirements
ENG-201: Refactoring MUST NOT weaken authentication, authorization, confinement, privilege separation, audit logging, cryptographic verification, or error propagation at trust boundaries.
ENG-202: Canonical serialization, content digests, manifest/DAG identity, replay order, state transitions and deterministic results MUST remain unchanged unless a separately governed protocol change authorizes the difference.
ENG-203: Evidence producers and independent checkers MUST remain separable; no self-attested equivalence may be represented as independent verification.
ENG-204: Changes affecting verifier logic, signing, keys, untrusted artifacts, sandbox boundaries, or network behavior MUST receive explicit security review and adversarial/negative testing.
ENG-205: A frozen review subject MUST NOT be modified in place. Any successor requires a new immutable identity, change explanation, and applicable full review scope.
ENG-206: Runtime performance optimization MUST NOT introduce unbounded allocation, nondeterministic concurrency, hidden external dependencies, or loss of provenance.
ENG-207: No refactor authorizes credential use, deployment, network execution, production charges, or bypass of existing owner/reviewer gates.

## 7. Machine-checkable evidence record
An EVR-ENG-01 conformance record MUST include:
- standard_id, standard_version, profile, status
- repository, baseline_commit, candidate_commit, toolchain
- changed_paths, change_intent, test_runs, reviewer_disposition
- invariant_checks (each with id, status, evidence_ref)
- exceptions (each with rule_id, rationale, approval_ref)
- artifact_digests and evidence references when applicable
Statuses: PASS, FAIL, NOT_RUN, BLOCKED, INCONCLUSIVE. Overall PASS requires all applicable mandatory checks PASS and no unapproved exception. No automatic inference from absent evidence.

## 8. Required fixture families
F01 equivalent successful execution and byte-identical deterministic outputs.
F02 malformed/untrusted input remains rejected.
F03 authority-denied and privilege boundary remain denied.
F04 canonical serialization, manifest, artifact and digest continuity.
F05 failure-path and externally visible error-contract continuity.
F06 replay equivalence across supported environments, where claimed.
F07 independent verifier detects an intentionally corrupted artifact.
F08 negative fixture: missing evidence cannot yield PASS.
F09 negative fixture: frozen review subject mutation is rejected.
F10 performance baseline and candidate measured on same workload, if a performance claim is made.
Fixture implementations MUST bind to actual project schemas and executables; this document does not claim such tests have run.

## 9. Change procedure
1. Select profile and list protected invariants.
2. Freeze baseline and identify changed files.
3. Propose the smallest independently reviewable refactor.
4. Execute applicable fixtures and capture content-addressed evidence.
5. Obtain reviewer disposition and explicit governance approval where needed.
6. Merge only after existing project gates independently pass.
For R3: advisory-only until independent re-test and successor handoff; no modifications to the frozen packet, reviewer scope, or launch-critical gates.

## 10. Relationship to other standards
EVR-ENG-01 governs engineering process and evidence for refactors. It does not supersede EVR-01 series, runtime specifications, security policy, conformance protocols, or the independent review agreement. Any conflict is resolved in favor of the stricter existing requirement pending formal governance.

## 11. Attribution and licensing
Inspired by the public PufferLib 5.0 SKILL_ISSUES.md guidance; this text is independently authored and is not a copy of that guide. Licensing and formal standard designation remain subject to repository governance and legal review.
