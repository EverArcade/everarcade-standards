# EVR-01B
# EverArcade Verification Package Layout Standard
## Version 1.0 Candidate

**Status:** Candidate Standard  
**Category:** Normative  
**Identifier:** EVR-01B  
**Parent Standard:** EVR-01  
**Companion Standard:** EVR-01A  
**Version:** `1.0.0-candidate.1`

---

# 1. Purpose

EVR-01B defines the canonical machine-verifiable layout of an EverArcade Verification Package.

EVR-01 defines the ceremony.

EVR-01A defines the machine-readable verification record.

EVR-01B defines the package that carries the frozen candidate, verification tooling, evidence boundaries, manifests, reports, and authenticity material required to perform that ceremony.

---

# 2. Design Goals

A conforming package SHALL be:

- transportable;
- independently inspectable;
- content-addressable;
- cryptographically authenticatable;
- reproducible where practical;
- explicit about mutable and immutable regions;
- suitable for offline review;
- suitable for automated validation.

---

# 3. Canonical Root Layout

A conforming package SHALL use the following root structure:

```text
PACKAGE/
├── README.md
├── HANDOFF.md
├── CANDIDATE-RECORD.md
├── RELEASE-RECORD.md
├── VERIFICATION-INSTRUCTIONS.md
├── ACCEPTANCE-CRITERIA.md
├── PACKAGE-MANIFEST.json
├── SHA256SUMS
├── SHA256SUMS.minisig
├── candidate/
├── verification/
├── fixtures/
├── schemas/
├── expected-results/
├── evidence/
├── reviewer-evidence/
├── reports/
└── provenance/
```

Projects MAY add files or directories only through the extension mechanism defined in this standard.

---

# 4. Immutable and Mutable Regions

The following regions SHALL be immutable after package signing:

- all required root documents;
- `PACKAGE-MANIFEST.json`;
- `SHA256SUMS`;
- `candidate/`;
- `verification/`;
- `fixtures/`;
- `schemas/`;
- `expected-results/`;
- `evidence/`;
- `provenance/`.

The following regions MAY be populated after delivery:

- `reviewer-evidence/`;
- `reports/`, when reviewer reports are delivered with the package rather than separately.

Submitters SHALL NOT prepopulate `reviewer-evidence/`.

Any submitter-created file in `reviewer-evidence/` is a conformance failure.

---

# 5. Required Root Documents

## 5.1 README.md

SHALL provide:

- package name;
- package version;
- candidate identifier;
- package class;
- verification entry point;
- signing status;
- high-level contents.

## 5.2 HANDOFF.md

SHALL provide reviewer-facing instructions and SHALL identify:

- required tools;
- expected execution order;
- known environment assumptions;
- offline or network requirements;
- expected outputs;
- stop conditions.

## 5.3 CANDIDATE-RECORD.md

SHALL bind the package to one immutable candidate.

## 5.4 RELEASE-RECORD.md

SHALL record release identity, package digest, archive digest where applicable, signing status, and release authority.

## 5.5 VERIFICATION-INSTRUCTIONS.md

SHALL define exact verification procedures.

## 5.6 ACCEPTANCE-CRITERIA.md

SHALL define measurable review objectives and acceptance gates.

## 5.7 PACKAGE-MANIFEST.json

SHALL conform to the EVR-01B package manifest schema.

## 5.8 SHA256SUMS

SHALL contain the checksum manifest for all protected package artifacts.

## 5.9 SHA256SUMS.minisig

SHALL be present when the package signing status is `SIGNED`.

---

# 6. Canonical Directories

## 6.1 candidate/

Contains the frozen artifact under review.

It SHALL NOT contain reviewer outputs.

## 6.2 verification/

Contains shipped verification tools and entry points.

Every executable entry point SHALL be declared in `PACKAGE-MANIFEST.json`.

## 6.3 fixtures/

Contains deterministic positive, negative, and hostile inputs.

Fixtures SHALL be classified in the package manifest.

## 6.4 schemas/

Contains machine-readable schemas required for verification.

## 6.5 expected-results/

Contains expected values that the reviewer is required to independently reproduce.

## 6.6 evidence/

Contains submitter evidence only.

## 6.7 reviewer-evidence/

Reserved exclusively for independent reviewer evidence.

It SHALL be empty at package publication.

## 6.8 reports/

Contains human-readable ceremony reports when packaged with the reviewed artifact.

## 6.9 provenance/

Contains package construction provenance, tool versions, source identity, and build metadata.

---

# 7. Package Manifest

The package manifest SHALL describe:

- package identity;
- parent EVR version;
- package class;
- candidate identity;
- layout version;
- required root files;
- declared directories;
- protected paths;
- mutable review paths;
- verification entry points;
- fixture classes;
- required tools;
- network policy;
- signing state;
- extensions.

The manifest is descriptive metadata.

Reviewers SHALL independently verify every material claim it contains.

---

# 8. Path Rules

All package paths SHALL:

- be relative to the package root;
- use `/` as the separator;
- exclude `.` and `..` path segments;
- exclude absolute paths;
- exclude NUL bytes;
- remain unique after Unicode normalization and case-folding checks.

Packages intended for cross-platform review SHOULD avoid filenames that collide on case-insensitive filesystems.

Symlinks SHALL be prohibited by default.

An extension MAY permit symlinks only with an explicit target policy and hostile traversal tests.

---

# 9. Checksum Coverage

`SHA256SUMS` SHALL cover every protected file except:

- `SHA256SUMS` itself;
- `SHA256SUMS.minisig`;
- files created exclusively inside mutable reviewer regions after publication.

The package manifest SHALL explicitly declare checksum exclusions.

Undeclared exclusions are nonconforming.

Checksum entries SHALL use normalized relative paths.

---

# 10. Verification Entry Points

At least one primary verification entry point SHALL be declared.

An entry point SHALL define:

- stable identifier;
- executable path;
- invocation;
- expected successful exit code;
- network policy;
- working directory;
- output artifacts;
- required tools.

Entry points SHALL NOT depend upon undocumented environment variables or private infrastructure.

---

# 11. Fixture Classification

Fixtures SHALL be classified as:

- `POSITIVE`
- `NEGATIVE`
- `HOSTILE`
- `MIGRATION`
- `REPLAY`
- `PERFORMANCE`
- `OTHER`

A package claiming hostile verification SHALL declare at least one `HOSTILE` fixture or a hostile-generation procedure.

---

# 12. Network Policy

The package SHALL declare one of:

- `OFFLINE_REQUIRED`
- `OFFLINE_PREFERRED`
- `NETWORK_RESTRICTED`
- `NETWORK_REQUIRED`

Every external dependency SHALL be declared.

A package claiming `OFFLINE_REQUIRED` SHALL fail validation if any verification entry point declares network access.

---

# 13. Signing State

Signing state SHALL be one of:

- `SIGNED`
- `NOT_SIGNED`
- `NOT_REQUIRED`

When `SIGNED`:

- `SHA256SUMS.minisig` SHALL exist;
- signing authority SHALL be declared;
- key identifier SHALL be declared;
- signature algorithm SHALL be declared.

Signing authenticates origin.

It does not establish correctness.

---

# 14. Extensions

Additional package content SHALL be declared under `extensions`.

An extension SHALL define:

- namespace;
- additional paths;
- whether each path is protected or mutable;
- validation rules;
- applicable EVR extension standard.

Extensions SHALL NOT redefine required EVR-01B path meanings.

---

# 15. Package Validation

A conforming package SHALL pass:

1. manifest schema validation;
2. required-path validation;
3. forbidden-path validation;
4. duplicate and collision checks;
5. checksum coverage validation;
6. signing-state validation;
7. reviewer-evidence emptiness validation;
8. entry-point existence validation;
9. network-policy validation;
10. extension-path validation.

Schema validation alone is insufficient.

---

# 16. Archive Construction

When archived, the package SHOULD use deterministic construction.

Archive generation SHOULD normalize:

- file ordering;
- timestamps;
- owner and group identifiers;
- permission bits where practical;
- path separators.

The archive digest SHALL be recorded in the release record and EVR-01A record.

---

# 17. Security Requirements

Validators SHALL reject:

- absolute paths;
- path traversal;
- undeclared symlinks;
- duplicate archive members;
- case-folding collisions;
- protected files absent from checksums;
- checksum entries escaping the package root;
- prepopulated reviewer evidence;
- executable files not declared in the manifest;
- unexpected files when strict mode is enabled.

---

# 18. Minimum Conformance

A package conforms to EVR-01B only when:

- its manifest validates;
- all required files and directories exist;
- protected content is completely checksummed;
- signing state matches package contents;
- reviewer evidence is empty at publication;
- verification entry points exist;
- path safety checks pass;
- all semantic layout rules pass.

---

# 19. Relationship to EVR-01A

An EVR-01A record SHOULD reference the exact EVR-01B package manifest and package digest used in the ceremony.

The EVR-01A record and EVR-01B manifest SHALL identify the same candidate and package.

A mismatch is a blocking identity failure.

---

# 20. Guiding Principle

A verification package SHALL not merely contain evidence.

It SHALL make evidence boundaries, candidate identity, verification procedures, and package integrity machine-checkable.
