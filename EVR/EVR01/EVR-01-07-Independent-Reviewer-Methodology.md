# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 7 — Independent Reviewer Methodology

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-07

---

# 1. Purpose

This chapter defines the normative methodology used by an Independent Reviewer when conducting an EverArcade Independent Verification Ceremony.

The methodology exists to ensure that every reviewer performs substantially the same technical process, regardless of implementation language, organization, or project.

The objective is reproducible evidence.

Not identical opinions.

---

# 2. Fundamental Rule

The Independent Reviewer SHALL independently establish every material technical claim relied upon by the review.

Whenever independent establishment is practical, reviewer conclusions SHALL be based upon independently reproduced evidence rather than submitter assertions.

---

# 3. Review Philosophy

The reviewer does not attempt to prove that software is perfect.

The reviewer attempts to answer a narrower question:

> Can I independently reproduce the submitter's technical claims?

Every finding ultimately answers one of four questions:

- Is the candidate authentic?
- Is the candidate reproducible?
- Is the implementation consistent with its claims?
- Are the remaining uncertainties honestly disclosed?

---

# 4. Evidence Hierarchy

Evidence SHALL be collected in the following order of confidence.

## Level 1 — Independent Execution

Evidence personally reproduced by the reviewer.

Highest confidence.

---

## Level 2 — Independent Recalculation

Evidence derived from independently recomputed values.

Examples:

- SHA-256
- canonical serialization
- replay roots
- signatures

---

## Level 3 — Independent Inspection

Evidence established through direct inspection of implementation or documentation.

---

## Level 4 — Submitter Claims

Statements supplied by the submitter that have not yet been independently reproduced.

Claims SHALL NOT be treated as evidence.

---

# 5. Canonical Review Sequence

The reviewer SHOULD perform the ceremony in the following order.

```
Authenticate

↓

Identify

↓

Inspect

↓

Execute

↓

Reproduce

↓

Attack

↓

Document

↓

Verdict
```

Projects MAY insert additional review stages.

They SHALL NOT omit required stages.

---

# 6. Stage One — Authenticate

The reviewer SHALL establish package authenticity.

This includes:

- package identity
- checksum verification
- signature verification
- signing authority verification

Failure terminates the ceremony.

---

# 7. Stage Two — Establish Identity

The reviewer SHALL independently establish candidate identity.

Identity SHOULD include:

- repository
- commit
- package digest
- archive digest
- version
- candidate identifier

Every later finding SHALL reference this identity.

---

# 8. Stage Three — Documentation Review

The reviewer SHALL review:

- candidate record
- verification instructions
- release notes
- residual disclosures
- acceptance criteria

Documentation review establishes expectations.

It does not replace execution.

---

# 9. Stage Four — Independent Execution

The reviewer SHALL independently execute required verification procedures.

Examples include:

- verification scripts
- replay
- validators
- migration tests
- deterministic builds

Execution SHALL use reviewer-controlled environments whenever practical.

---

# 10. Stage Five — Independent Reproduction

Whenever the package claims:

- counts
- digests
- signatures
- replay roots
- deterministic outputs

the reviewer SHALL independently reproduce them.

Published values SHALL NOT be accepted without reproduction.

---

# 11. Stage Six — Hostile Verification

The reviewer SHALL attempt to invalidate important claims whenever hostile verification exists.

Examples include:

- malformed inputs
- signature failures
- checksum failures
- replay corruption
- invalid schemas
- canonicalization failures

Hostile verification increases confidence that successful cases are meaningful.

---

# 12. Stage Seven — Inspection

The reviewer SHALL inspect implementation consistency.

Inspection SHOULD identify:

- contradictory documentation
- impossible claims
- unreachable code paths
- placeholder implementations
- unverifiable assertions

Inspection supplements execution.

It does not replace execution.

---

# 13. Stage Eight — Evidence Recording

Every material finding SHALL be recorded.

Evidence SHOULD include:

- command executed
- observed output
- affected artifact
- supporting files
- reproduction steps

Evidence SHALL permit later review.

---

# 14. Verification Principles

Independent reviewers SHALL follow these principles.

---

## Principle One

Never trust counts.

Recompute them.

---

## Principle Two

Never trust hashes.

Recalculate them.

---

## Principle Three

Never trust signatures.

Verify them.

---

## Principle Four

Never trust replay.

Replay it.

---

## Principle Five

Never trust tests.

Run them.

---

## Principle Six

Never trust documentation.

Compare it to implementation.

---

## Principle Seven

Never trust validators.

Validate the validator.

---

## Principle Eight

Never trust success.

Attempt failure.

---

# 15. Verification of Verification

Where practical, the reviewer SHALL verify the verification system itself.

Examples include:

- intentionally corrupting fixtures
- modifying checksums
- invalidating signatures
- altering manifests

The reviewer SHALL establish that verification mechanisms actually detect failure.

---

# 16. Reviewer Independence

The reviewer SHALL avoid relying upon:

- unpublished instructions
- undocumented procedures
- privileged access
- verbal assurances

Reviews SHALL remain reproducible by future reviewers.

---

# 17. Findings

Every finding SHALL belong to one of three categories.

## Observation

An objective technical fact.

---

## Residual

Known uncertainty.

---

## Recommendation

Suggested future improvement.

Recommendations SHALL NOT be presented as findings.

---

# 18. Evidence Requirements

Every significant finding SHOULD include:

- supporting evidence
- reproduction method
- affected artifact
- reviewer conclusion

Where possible, findings SHOULD reference:

- filenames
- sections
- line numbers
- commands

---

# 19. Reviewer Language

Reviewers SHOULD distinguish between certainty levels.

Examples include:

```
Verified

Independently reproduced

Observed

Unable to reproduce

Unable to determine

Not evaluated

Deferred
```

Speculative language SHOULD be avoided.

---

# 20. Review Completeness

A review SHALL document:

what was reviewed,

what was not reviewed,

and why.

Silence SHALL NOT imply verification.

---

# 21. Review Boundaries

The reviewer SHALL avoid expanding review scope beyond documented objectives unless new evidence requires it.

Out-of-scope observations MAY be documented separately.

---

# 22. Review Outcomes

Independent reviewers SHALL assign one of the following verdict classes.

## PASS

All required verification completed successfully.

No material residuals affecting acceptance.

---

## PASS WITH DEBT

Verification succeeded.

Residual technical debt remains.

Debt does not invalidate findings.

---

## PASS WITH CONDITIONS

Verification succeeded.

Specific conditions SHALL be satisfied before acceptance.

Conditions SHALL be explicitly identified.

---

## FAIL

Material technical claims could not be independently reproduced.

The candidate failed verification.

---

## BLOCKED

Verification could not be completed.

The reviewer does not possess sufficient evidence to issue a technical verdict.

---

# 23. Evidence Preservation

Reviewer evidence SHALL remain immutable after publication.

Corrections SHALL be published as successor review records.

Historical findings SHALL remain preserved.

---

# 24. Professional Conduct

Independent reviewers SHALL:

- remain objective;
- avoid speculation;
- distinguish evidence from opinion;
- acknowledge uncertainty;
- preserve reproducibility.

Reviewers are evaluating artifacts.

Not people.

---

# 25. Normative Requirements

An EVR-01 conforming Independent Reviewer SHALL:

- authenticate the package before review;
- establish candidate identity;
- independently execute required verification;
- independently reproduce material claims;
- perform hostile verification where provided;
- distinguish findings from recommendations;
- preserve reviewer evidence;
- assign an EVR verdict class;
- document review boundaries;
- preserve historical findings.

---

# 26. Guiding Maxim

The Independent Reviewer does not create trust.

The reviewer creates evidence.

Trust emerges because others can independently reproduce the same evidence.

---

# 27. Transition

The Independent Reviewer Methodology defines **how evidence is created**.

The next chapter defines **how that evidence is preserved, attributed, and maintained through an immutable chain of custody**, ensuring that every observation can be traced from the reviewed candidate to the final published verdict.
