# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 5 — Package Construction

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-05

---

# 1. Purpose

This chapter defines the construction of an EverArcade Verification Package.

The Verification Package is the transportable artifact delivered to an independent reviewer.

Its purpose is to preserve:

- identity
- integrity
- authenticity
- reproducibility
- evidence boundaries

while remaining independent of any specific implementation technology.

---

# 2. Design Objectives

A Verification Package SHALL:

- completely describe the reviewed candidate;
- allow independent verification;
- preserve candidate identity;
- separate submitter evidence from reviewer evidence;
- support offline verification where practical;
- support cryptographic authentication;
- remain deterministic.

---

# 3. Verification Package Definition

A Verification Package consists of every artifact required for an independent reviewer to perform the verification ceremony.

A package SHALL contain:

- candidate identity
- package identity
- verification instructions
- required tooling
- verification manifests
- evidence
- expected outputs
- package integrity information

---

# 4. Canonical Directory Layout

The following directory layout is RECOMMENDED.

```text
PACKAGE/

README.md

HANDOFF.md

CANDIDATE-RECORD.md

RELEASE-RECORD.md

VERIFICATION-INSTRUCTIONS.md

ACCEPTANCE-CRITERIA.md

SHA256SUMS

SHA256SUMS.minisig

package/

candidate/

verification/

fixtures/

schemas/

expected-results/

evidence/

reviewer-evidence/

provenance/
```

Projects MAY extend this layout.

Required directories SHALL retain their meaning.

---

# 5. Required Files

Every Verification Package SHALL include:

## README

Human-readable package overview.

---

## HANDOFF

Instructions directed toward the independent reviewer.

---

## Candidate Record

Defines immutable candidate identity.

---

## Verification Instructions

Defines the expected verification procedure.

---

## SHA256SUMS

Canonical checksum manifest.

---

## Verification Tooling

Executable verification scripts or equivalent procedures.

---

## Evidence

Submitter evidence supporting package preparation.

---

## Provenance

Information describing package origin.

---

# 6. Candidate Directory

The candidate directory SHOULD contain:

- frozen implementation artifacts;
- package metadata;
- manifests;
- configuration;
- package descriptors.

The Candidate directory SHALL remain immutable once frozen.

---

# 7. Verification Directory

The verification directory SHALL contain the tools required to perform verification.

Examples include:

- verification scripts;
- replay runners;
- hostile tests;
- validators;
- helper utilities.

Verification tooling SHALL be versioned.

---

# 8. Fixtures

Fixtures define deterministic inputs.

Fixtures SHOULD include:

- replay inputs;
- canonical JSON;
- hostile examples;
- expected outputs;
- migration inputs.

Fixtures SHALL remain immutable.

---

# 9. Expected Results

Expected results document the anticipated outcome of verification.

Expected results MAY include:

- replay digests;
- test counts;
- hostile counts;
- expected failures;
- performance baselines.

Expected results SHALL be independently reproduced.

---

# 10. Evidence Directory

Submitter evidence SHALL reside only within the Evidence directory.

Examples include:

- preparation logs;
- package creation logs;
- signing ceremony records;
- checksum generation;
- build transcripts.

Evidence SHALL identify:

- creator;
- timestamp;
- reviewed candidate.

---

# 11. Reviewer Evidence Directory

Reviewer evidence SHALL reside exclusively within:

```
reviewer-evidence/
```

Reviewer evidence SHALL remain empty before package delivery.

Submitters SHALL NOT populate reviewer evidence.

Independent reviewers SHALL NOT modify submitter evidence.

---

# 12. Provenance

The Provenance directory records package origin.

Examples include:

- source manifest;
- command history;
- package generator version;
- repository metadata;
- build metadata.

Provenance SHALL describe package construction.

It SHALL NOT replace independent verification.

---

# 13. Package Manifest

Every Verification Package SHOULD include a Package Manifest.

The manifest SHOULD identify:

- package version;
- package type;
- layout version;
- candidate identifier;
- archive identifier;
- verification entry point;
- signing status;
- required external tools.

---

# 14. Package Identity

Package identity SHALL uniquely identify the verification package.

Identity SHOULD include:

- package name;
- package version;
- package digest;
- archive digest;
- release identifier.

Package identity SHALL remain stable throughout review.

---

# 15. Package Integrity

Package integrity SHALL be established through independently reproducible checksums.

Checksum manifests SHALL:

- cover all protected artifacts;
- remain deterministic;
- identify excluded artifacts.

Verification SHALL independently recompute all published digests.

---

# 16. Authenticity

Authenticity is established through detached signatures.

Signing SHALL occur only after:

- package construction;
- documentation completion;
- checksum generation.

Signing procedures are defined in Chapter 6.

---

# 17. Evidence Boundaries

Verification Packages SHALL preserve strict evidence boundaries.

The following classes SHALL remain distinct:

```
Implementation

↓

Package

↓

Submitter Evidence

↓

Reviewer Evidence

↓

Acceptance Records
```

Artifacts SHALL NOT move between evidence classes.

---

# 18. Package Completeness

A package SHALL be considered complete only when an independent reviewer can perform the verification ceremony without requiring undocumented artifacts.

Missing required artifacts SHALL be documented as residuals or blockers.

---

# 19. Package Portability

Verification Packages SHOULD remain portable.

Reviewers SHOULD be able to:

- extract;
- inspect;
- verify;
- replay;
- authenticate

using documented procedures.

Undocumented environmental assumptions SHOULD be avoided.

---

# 20. Deterministic Construction

Building the same Verification Package from the same Candidate SHOULD produce equivalent package contents.

Differences SHALL be documented.

Examples include:

- timestamps;
- platform metadata;
- archive implementation differences.

Where deterministic construction is impossible, residuals SHALL document the limitation.

---

# 21. Package Transport

Verification Packages MAY be transported through any reliable medium.

Examples include:

- Git repositories;
- compressed archives;
- physical media;
- secure file transfer.

Transport SHALL preserve package integrity.

Authentication SHALL occur after transport.

---

# 22. Package Modification

Once Candidate Freeze completes:

The package SHALL NOT be modified except as permitted by EVR-01.

Permitted modifications include:

- reviewer evidence;
- acceptance records;
- successor package creation.

Changes affecting reviewed artifacts SHALL create a successor candidate.

---

# 23. Package Validation

Before release, the Submitter SHALL verify:

- directory completeness;
- checksum correctness;
- documentation completeness;
- package integrity;
- archive integrity.

The Independent Reviewer SHALL independently repeat these checks.

---

# 24. Canonical Package Lifecycle

```
Implementation

↓

Candidate Freeze

↓

Verification Package

↓

Checksums

↓

Signature

↓

Distribution

↓

Independent Verification

↓

Reviewer Evidence

↓

Verdict

↓

Acceptance
```

No lifecycle stage SHALL be skipped.

---

# 25. Package Extensions

Individual EverArcade specifications MAY define additional package requirements.

Examples include:

- Founding World Packages
- Runtime Packages
- Protocol Packages
- Compiler Packages
- Platform Packages
- AI Evaluation Packages

Extensions SHALL remain compatible with EVR-01.

---

# 26. Conformance Requirements

An EVR-01 conforming Verification Package SHALL:

- preserve candidate identity;
- preserve package integrity;
- separate submitter and reviewer evidence;
- provide verification tooling;
- provide verification instructions;
- provide deterministic checksum manifests;
- preserve provenance;
- prohibit silent modification after Candidate Freeze.

---

# 27. Transition

The Verification Package defines **what** is delivered to an independent reviewer.

The next chapter defines **how that package becomes cryptographically authentic** through the EverArcade signing ceremony.

Only after authenticity has been established may an Independent Verification Ceremony formally begin.
