# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 8 — Evidence and Chain of Custody

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-08

---

# 1. Purpose

This chapter defines how evidence produced during an EverArcade Independent Verification Ceremony is created, attributed, preserved, and transferred.

Evidence is the primary product of the verification ceremony.

The verdict is only a summary.

Future reviewers MUST always be able to evaluate the evidence independently of the verdict.

---

# 2. Evidence Principles

Every evidence artifact SHALL satisfy the following principles.

## Principle 1

Evidence SHALL be attributable.

---

## Principle 2

Evidence SHALL be immutable.

---

## Principle 3

Evidence SHALL be reproducible.

---

## Principle 4

Evidence SHALL identify the reviewed Candidate.

---

## Principle 5

Evidence SHALL preserve historical context.

---

## Principle 6

Evidence SHALL remain distinguishable from opinion.

---

# 3. Definition of Evidence

Evidence consists of independently observed technical facts recorded during the verification ceremony.

Evidence MAY include:

- command transcripts
- terminal output
- verification reports
- replay output
- hostile test results
- checksum verification
- signature verification
- screenshots
- generated manifests
- build logs
- review notes

Only independently established observations constitute evidence.

---

# 4. Evidence Classes

EVR-01 defines four evidence classes.

## Submitter Evidence

Produced before review.

Examples:

- package generation logs
- build records
- package manifests

---

## Reviewer Evidence

Produced during independent verification.

Examples:

- replay execution
- hostile execution
- checksum verification
- signature verification

---

## Acceptance Evidence

Produced by the Accepting Authority.

Examples:

- acceptance records
- governance decisions
- publication approvals

---

## Historical Evidence

Evidence preserved from previous ceremonies.

Historical evidence SHALL NOT be modified.

---

# 5. Evidence Identity

Every evidence artifact SHALL identify:

- reviewer
- reviewed Candidate
- evidence type
- creation time
- artifact identity
- EVR specification version

Evidence SHALL remain attributable.

---

# 6. Chain of Custody

Chain of Custody documents the lifecycle of verification evidence.

The chain begins when the Candidate is frozen.

The chain ends when the review is archived.

Every transition SHALL be documented.

---

# 7. Custody Stages

The canonical custody sequence is:

```
Candidate Freeze

↓

Package Construction

↓

Signing

↓

Distribution

↓

Receipt

↓

Verification

↓

Evidence Generation

↓

Verdict

↓

Acceptance

↓

Archival
```

Each stage SHALL preserve identity.

---

# 8. Custody Requirements

Each custody transition SHALL identify:

- previous custodian
- new custodian
- transferred artifact
- transfer method
- transfer date

Digital transfer MAY replace physical signatures where appropriate.

---

# 9. Evidence Integrity

Evidence SHALL NOT be modified after publication.

Corrections SHALL produce successor evidence.

Original evidence SHALL remain preserved.

---

# 10. Evidence Authenticity

Evidence SHOULD be authenticated.

Authentication MAY include:

- digital signatures
- authenticated digests
- immutable storage
- append-only logs

Authentication increases confidence.

It does not replace reproducibility.

---

# 11. Evidence Storage

Evidence SHOULD remain:

- durable
- independently retrievable
- versioned
- backed up

Storage technology is implementation-specific.

---

# 12. Evidence References

Every finding SHOULD reference supporting evidence.

Evidence references MAY include:

- filenames
- section identifiers
- line numbers
- command identifiers
- transcript identifiers
- replay identifiers

Future reviewers SHALL be able to locate supporting evidence.

---

# 13. Review Notes

Reviewer notes MAY supplement evidence.

Reviewer notes SHALL clearly distinguish:

- observations
- hypotheses
- recommendations

Only observations constitute evidence.

---

# 14. Transcript Preservation

Command transcripts SHOULD be preserved whenever practical.

Transcripts SHOULD include:

- executed command
- observed output
- exit status
- execution environment

Edited transcripts SHALL be identified as edited.

---

# 15. Generated Evidence

Generated artifacts MAY become evidence.

Examples include:

- replay reports
- verification certificates
- canonical outputs
- generated manifests

Generated artifacts SHALL identify the software version that produced them.

---

# 16. Reproducibility

Evidence SHALL permit independent reproduction whenever practical.

Reviewers SHOULD provide sufficient information for another reviewer to reproduce the same observation.

Evidence that cannot be reproduced SHALL identify why.

---

# 17. Evidence Ownership

Submitter Evidence belongs to the Submitter.

Reviewer Evidence belongs to the Reviewer.

Acceptance Evidence belongs to the Accepting Authority.

Ownership SHALL remain preserved.

Ownership SHALL NOT imply authority over technical conclusions.

---

# 18. Evidence Separation

Evidence SHALL remain separated by origin.

The following SHALL NOT be merged without attribution:

- submitter evidence
- reviewer evidence
- acceptance evidence

Merged reports SHALL preserve original attribution.

---

# 19. Evidence Retention

Projects SHOULD define retention policies.

Historical evidence supporting published reviews SHOULD remain permanently available whenever practical.

Loss of historical evidence SHALL be documented.

---

# 20. Evidence Redaction

Evidence MAY be redacted only when necessary to protect:

- private keys
- credentials
- personally identifiable information
- confidential operational secrets

Redaction SHALL NOT conceal technical findings.

Redacted material SHALL be identified.

---

# 21. Evidence Archival

Completed ceremonies SHOULD be archived.

Archived evidence SHALL preserve:

- candidate identity
- reviewer identity
- verdict
- supporting evidence
- chain of custody

Archives SHALL remain read-only.

---

# 22. Successor Evidence

If a review requires correction:

A successor evidence package SHALL be created.

The successor SHALL identify:

- superseded evidence
- reason for replacement
- corrected findings

Previous evidence SHALL remain preserved.

---

# 23. Evidence Trust

Evidence derives its authority from:

- independent observation
- reproducibility
- attribution
- preservation

Authority SHALL NOT derive solely from reviewer identity.

---

# 24. Chain of Custody Failures

Chain of Custody SHALL be considered broken if:

- candidate identity cannot be established;
- evidence origin cannot be determined;
- evidence has been modified without attribution;
- evidence cannot be associated with the reviewed Candidate.

Broken custody SHALL be documented.

Its impact on the review SHALL be assessed.

---

# 25. Conformance Requirements

An EVR-01 conforming implementation SHALL:

- preserve evidence attribution;
- preserve evidence immutability;
- document custody transitions;
- separate evidence classes;
- preserve historical evidence;
- identify evidence references;
- document evidence corrections.

---

# 26. Guiding Principle

Evidence exists so that future reviewers do not need to trust previous reviewers.

They need only reproduce the same observations.

---

# 27. Transition

Evidence answers the question:

> "What was independently observed?"

The next chapter answers:

> "How are those observations converted into standardized technical verdicts and conformance decisions?"

Those verdicts provide a consistent language for communicating verification outcomes across every EverArcade project.
