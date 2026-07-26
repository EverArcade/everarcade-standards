# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 4 — Candidate Freeze

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-04

---

# 1. Purpose

This chapter defines the Candidate Freeze process.

Candidate Freeze establishes the immutable technical identity of an artifact submitted for independent verification.

No verification ceremony may begin before a candidate has been successfully frozen.

---

# 2. Rationale

Independent verification is meaningful only when every participant evaluates exactly the same artifact.

If the reviewed artifact changes during review, the review becomes invalid because different reviewers are no longer evaluating the same candidate.

Candidate Freeze prevents this class of failure.

---

# 3. Definition

A Candidate is an immutable snapshot of an artifact selected for independent verification.

A Candidate Freeze is the process by which that snapshot receives a permanent identity.

Once frozen, every technical finding applies only to that candidate.

---

# 4. Candidate Identity

Every Candidate SHALL possess a complete technical identity.

Candidate identity SHALL include, where applicable:

- repository
- remote repository
- branch
- commit identifier
- tree identifier
- parent commit
- version
- package version
- archive digest
- package digest
- release identifier
- signing authority
- signature identity

Additional identity fields MAY be defined by package-specific standards.

---

# 5. Candidate Identity Principles

Candidate identity SHALL be:

- immutable
- reproducible
- globally unique within the repository history
- independently recomputable
- sufficient to identify exactly one reviewed object

Candidate identity SHALL NOT rely upon mutable references such as branch names alone.

---

# 6. Candidate Freeze Preconditions

A candidate SHALL NOT be frozen unless:

- implementation work intended for review has completed;
- required documentation exists;
- package construction is complete;
- expected verification procedures are documented;
- known residuals have been disclosed;
- implementation boundaries have been identified.

---

# 7. Repository State

At the time of Candidate Freeze:

The working tree SHALL be clean.

The candidate SHALL identify:

- repository path
- repository remote
- current branch
- current commit
- current tree

Any local modifications SHALL be resolved before freezing.

---

# 8. Package Identity

The frozen package SHALL identify:

- package name
- package version
- package type
- package layout version
- archive filename
- archive digest
- checksum manifest
- package manifest

The package SHALL uniquely identify the reviewed artifact.

---

# 9. Archive Requirements

When archive distribution is used:

The archive SHALL:

- preserve directory structure;
- preserve file contents;
- preserve executable permissions where required;
- possess an independently reproducible digest.

The archive SHALL become part of candidate identity.

---

# 10. Candidate Manifest

Every candidate SHALL include a Candidate Manifest.

The manifest SHOULD contain:

- artifact identity;
- package identity;
- repository identity;
- implementation version;
- package version;
- build metadata;
- verification entry points;
- expected outputs;
- declared residuals.

The manifest SHALL be treated as descriptive metadata.

It does not replace independent verification.

---

# 11. Frozen Boundaries

Once Candidate Freeze completes:

The following SHALL become immutable:

- implementation under review;
- package contents;
- archive;
- manifests;
- checksums;
- candidate identity.

Changes after Candidate Freeze SHALL create a successor candidate.

---

# 12. Successor Candidates

A successor candidate is a modified implementation intended to replace an earlier reviewed candidate.

Examples include:

- bug fixes;
- documentation corrections affecting verification;
- security patches;
- replay corrections;
- packaging corrections;
- feature additions.

Successor candidates SHALL receive independent identity.

Previous findings remain bound to the previous candidate.

---

# 13. Candidate Lineage

Candidate lineage SHOULD be documented.

Lineage SHOULD identify:

- predecessor candidate;
- successor candidate;
- parent commit;
- review history;
- superseded reviews.

Lineage enables historical traceability without rewriting previous findings.

---

# 14. Candidate Naming

Candidate identifiers SHOULD remain stable.

Recommended form:

```
PROJECT-MAJOR.MINOR[-QUALIFIER]
```

Examples:

```
CONTINUUM-05

EVL-03R

STUDIO-01R-C

WF-02

AUTH-01
```

Naming conventions MAY vary by project provided uniqueness is preserved.

---

# 15. Freeze Documentation

The freeze process SHALL document:

- freeze date;
- responsible submitter;
- repository identity;
- commit;
- tree;
- package digest;
- archive digest;
- known residuals.

This documentation becomes part of the permanent review record.

---

# 16. Forbidden Changes

The following actions SHALL invalidate the current Candidate:

- changing source files;
- changing package contents;
- rebuilding the archive differently;
- replacing manifests;
- changing expected outputs;
- modifying replay fixtures;
- replacing verification scripts.

Any such modification SHALL produce a successor candidate.

---

# 17. Permitted Changes

The following MAY occur after Candidate Freeze without creating a successor candidate, provided the reviewed artifact remains unchanged:

- independent reviewer evidence;
- review reports;
- acceptance decisions;
- external discussion;
- publication of additional explanatory material.

These materials SHALL remain clearly separated from the frozen candidate.

---

# 18. Candidate Authenticity

Candidate Freeze establishes identity.

It does not establish authenticity.

Authenticity is established later through the signing ceremony defined in Chapter 6.

Identity SHALL exist before authenticity.

---

# 19. Candidate Completeness

Before review begins, the candidate SHOULD contain everything required for an independent reviewer to perform the ceremony.

Examples include:

- verification scripts;
- replay fixtures;
- hostile tests;
- manifests;
- documentation;
- expected outputs.

Missing required artifacts SHALL be identified as residuals or blockers.

---

# 20. Freeze Verification

Before the Independent Verification Ceremony begins, the submitter SHALL verify:

- repository cleanliness;
- candidate identity;
- archive reproducibility;
- checksum generation;
- package completeness.

The reviewer SHALL independently repeat these checks.

---

# 21. Candidate Replacement

A frozen candidate SHALL NEVER be silently replaced.

If replacement becomes necessary:

1. close the current review;
2. preserve all findings;
3. create a successor candidate;
4. perform a new Candidate Freeze;
5. begin a new Independent Verification Ceremony.

Previous reviews SHALL remain permanently associated with their original candidate.

---

# 22. Conformance Requirements

An EVR-01 conforming implementation SHALL:

- establish immutable candidate identity;
- uniquely identify every reviewed artifact;
- preserve candidate lineage;
- prohibit silent candidate replacement;
- require successor candidates after technical modification;
- separate frozen artifacts from reviewer evidence;
- document all required candidate metadata.

---

# 23. Transition

Candidate Freeze establishes what is being reviewed.

The next chapter defines how that frozen candidate is transformed into a transportable verification package while preserving identity, integrity, and reproducibility.
