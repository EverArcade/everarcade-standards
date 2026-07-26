# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 2 — Trust Model

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-02

---

# 1. Purpose

This chapter defines the trust relationships governing the EverArcade Independent Verification Ceremony.

The objective of the ceremony is to establish technical confidence through independently reproducible evidence rather than institutional authority, reputation, or prior trust.

Every subsequent chapter of EVR-01 depends upon the trust model defined herein.

---

# 2. Fundamental Principle

EverArcade assumes that no technical claim is trustworthy merely because it was asserted.

Every claim SHALL progress through the following lifecycle:

```
Assertion
        ↓
Candidate
        ↓
Independent Reproduction
        ↓
Evidence
        ↓
Verdict
        ↓
Acceptance
```

Claims that are not independently reproduced remain claims.

---

# 3. Trust Domains

The verification ceremony consists of five independent trust domains.

## 3.1 Submitter Domain

The Submitter creates the candidate package.

The Submitter is trusted to:

- prepare artifacts
- describe the implementation
- provide evidence
- identify residuals

The Submitter is **not trusted** to validate their own claims.

---

## 3.2 Release Authority Domain

The Release Authority authenticates package identity.

Its responsibilities include:

- package signing
- checksum publication
- package identity
- cryptographic authenticity

The Release Authority does **not** certify correctness.

---

## 3.3 Independent Reviewer Domain

The Independent Reviewer establishes evidence.

The reviewer SHALL:

- independently recompute
- independently execute
- independently inspect
- independently reproduce

The reviewer SHALL NOT rely upon author assertions unless independently verified.

---

## 3.4 Accepting Authority Domain

The Accepting Authority determines whether reviewed artifacts become accepted EverArcade artifacts.

Acceptance SHALL consider:

- evidence
- residuals
- verdict
- project policy

Acceptance SHALL NOT alter technical findings.

---

## 3.5 Observer Domain

Observers consume the published evidence.

Observers may independently reproduce any published review.

No observer is required to trust the reviewer.

Instead, observers trust reproducibility.

---

# 4. Trust Boundaries

The following boundaries SHALL exist.

```
Submitter
      │
      │ prepares
      ▼

Candidate Package

      │
      │ authenticated
      ▼

Release Authority

      │
      │ transferred
      ▼

Independent Reviewer

      │
      │ produces
      ▼

Independent Evidence

      │
      │ evaluated
      ▼

Accepting Authority
```

Crossing a trust boundary always requires independently reproducible artifacts.

---

# 5. Trust Objects

Verification concerns five classes of trust objects.

## Identity

Identity answers:

"What exactly is being reviewed?"

Examples include:

- repository
- commit
- package digest
- archive digest
- tree
- signatures

---

## Integrity

Integrity answers:

"Has anything changed?"

Integrity SHALL be independently verified.

---

## Authenticity

Authenticity answers:

"Who produced this package?"

Authenticity SHALL be cryptographically established whenever practical.

---

## Evidence

Evidence answers:

"What was independently observed?"

Evidence SHALL be reproducible.

---

## Verdict

Verdicts summarize evidence.

They SHALL never replace evidence.

---

# 6. Trust Does Not Flow Through People

EverArcade intentionally minimizes trust in individuals.

Instead, trust flows through artifacts.

Therefore:

A reviewer SHALL trust:

- reproducible checksums
- deterministic execution
- signatures
- replay
- independently generated evidence

A reviewer SHALL NOT trust:

- reputation
- prior success
- organizational affiliation
- verbal assurances
- undocumented procedures

---

# 7. Trust Through Reproduction

Whenever possible, technical claims SHALL be independently reproduced.

Examples include:

Instead of trusting:

```
74 hostile tests passed.
```

the reviewer SHALL execute:

```
74 hostile tests.
```

Instead of trusting:

```
Package digest:
abc...
```

the reviewer SHALL recompute:

```
sha256sum
```

Instead of trusting:

```
Replay succeeded.
```

the reviewer SHALL perform replay.

---

# 8. Independent Evidence

Evidence produced by the reviewer is authoritative for that review.

Reviewer evidence SHALL:

- remain immutable
- remain attributable
- remain reproducible
- identify the reviewed candidate

Reviewer evidence SHALL NOT overwrite author evidence.

Both evidence sets remain preserved.

---

# 9. Residual Trust

Verification does not eliminate uncertainty.

Residuals SHALL identify known limitations.

Examples include:

- dependency advisories
- unsigned packages
- deferred testing
- unavailable infrastructure
- future work

Residuals SHALL NOT be hidden.

---

# 10. Trust Failure

Trust is considered broken whenever:

- candidate identity changes
- checksums fail
- signatures fail
- replay cannot be reproduced
- claimed verification cannot be executed
- reviewer evidence cannot be reproduced

When trust is broken, the ceremony SHALL stop until the inconsistency is resolved.

---

# 11. Independent Review Philosophy

The reviewer is not attempting to prove perfection.

The reviewer is attempting to answer one question:

"Can I independently reproduce the submitter's technical claims?"

If the answer is yes:

confidence increases.

If the answer is no:

the discrepancy becomes evidence.

---

# 12. Trust Hierarchy

EverArcade defines the following hierarchy:

```
Assertion

↓

Claim

↓

Independent Reproduction

↓

Evidence

↓

Verdict

↓

Acceptance

↓

Operational Trust
```

No stage may be skipped.

---

# 13. Normative Requirements

An EVR-01 conforming implementation SHALL:

- establish immutable candidate identity;
- preserve trust boundaries;
- separate author evidence from reviewer evidence;
- authenticate package identity;
- require independent reproduction of technical claims;
- preserve residuals;
- prohibit silent modification of reviewed artifacts;
- maintain complete chain-of-custody.

---

# 14. Transition

Having defined the trust relationships governing the ceremony, the next chapter specifies the responsibilities assigned to each participant.

Those responsibilities are normative and form the operational basis for every independent verification ceremony conducted under EVR-01.
