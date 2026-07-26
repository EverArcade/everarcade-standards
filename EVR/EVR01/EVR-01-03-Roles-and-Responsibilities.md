# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 3 — Roles and Responsibilities

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-03

---

# 1. Purpose

This chapter defines the responsibilities, authorities, limitations, and required separation of duties for every participant in an EverArcade Independent Verification Ceremony.

Independent verification is only meaningful when no single participant controls every stage of the trust process.

The ceremony therefore distributes responsibility across distinct roles.

---

# 2. Separation of Duties

The verification ceremony SHALL separate the following activities:

- Artifact creation
- Candidate preparation
- Package authentication
- Independent verification
- Acceptance
- Operational deployment

Whenever practical, these responsibilities SHOULD be performed by different parties.

When organizational constraints require one individual to perform multiple roles, each role SHALL remain logically distinct and independently documented.

---

# 3. Primary Roles

EVR-01 defines five primary roles.

```
Submitter
        │
        ▼

Release Authority

        │
        ▼

Independent Reviewer

        │
        ▼

Accepting Authority

        │
        ▼

Observers
```

Each role possesses different authority.

No role inherits the authority of another.

---

# 4. Submitter

## Purpose

The Submitter prepares an artifact for independent review.

The Submitter owns the implementation.

The Submitter does not own the review.

---

## Responsibilities

The Submitter SHALL:

- prepare the candidate
- freeze the candidate
- prepare the review package
- identify known residuals
- document assumptions
- provide reproducible build instructions
- include required verification tooling
- identify expected results
- disclose deferred work
- preserve package integrity

---

## The Submitter SHALL NOT

The Submitter SHALL NOT:

- alter the candidate after freeze
- modify reviewer evidence
- remove reviewer findings
- redefine reviewer conclusions
- suppress residuals
- claim independent verification without an independent reviewer
- silently replace reviewed artifacts

---

## Submitter Authority

The Submitter has authority over:

- implementation
- package preparation
- documentation
- release notes
- implementation evidence

The Submitter has no authority over:

- independent findings
- reviewer evidence
- reviewer verdicts

---

# 5. Release Authority

## Purpose

The Release Authority authenticates package identity.

The Release Authority does not certify correctness.

---

## Responsibilities

The Release Authority SHALL:

- authenticate package identity
- sign approved release artifacts
- publish trusted public keys
- preserve signing policy
- maintain cryptographic continuity
- record signing ceremonies

---

## The Release Authority SHALL NOT

The Release Authority SHALL NOT:

- modify reviewed artifacts
- rewrite reviewer evidence
- alter findings
- approve technical correctness solely through signing

---

## Authority Scope

Signing proves origin.

Signing does not prove correctness.

---

# 6. Independent Reviewer

## Purpose

The Independent Reviewer transforms technical claims into independently reproduced evidence.

The reviewer does not work for the submitter during the review.

---

## Responsibilities

The reviewer SHALL:

- establish candidate identity
- independently recompute checksums
- independently verify signatures
- independently execute verification
- reproduce reported results
- execute hostile tests
- inspect documentation
- identify inconsistencies
- document residuals
- record evidence
- produce a verdict

---

## Reviewer Independence

The reviewer SHALL remain technically independent.

Reviewer conclusions SHALL NOT require submitter approval.

---

## Reviewer Authority

The reviewer owns:

- findings
- evidence
- verdict
- technical observations
- residual identification

The reviewer does not own:

- implementation
- release planning
- project priorities

---

## Reviewer Limitations

The reviewer SHALL avoid implementation work while acting as reviewer.

If implementation changes become necessary, review SHALL pause until a successor candidate exists.

---

# 7. Accepting Authority

## Purpose

The Accepting Authority determines whether an independently reviewed candidate becomes accepted by the governing organization.

Acceptance is a governance decision.

Verification is a technical process.

These activities remain distinct.

---

## Responsibilities

The Accepting Authority SHALL:

- review the independent evidence
- consider residuals
- evaluate project policy
- record acceptance decisions
- preserve reviewer findings

---

## The Accepting Authority SHALL NOT

The Accepting Authority SHALL NOT:

- modify reviewer evidence
- alter verdicts
- rewrite technical findings

Acceptance decisions may disagree with project priorities.

Technical findings remain unchanged.

---

# 8. Observer

Observers consume published verification artifacts.

Observers possess no authority over the ceremony.

Observers SHOULD be able to independently reproduce published evidence.

---

# 9. Optional Supporting Roles

Projects MAY define supporting roles.

Examples include:

- Security Reviewer
- Performance Reviewer
- Compliance Reviewer
- Documentation Reviewer
- Replay Auditor
- Cryptographic Auditor
- Domain Expert

Supporting reviewers SHALL clearly identify the scope of their review.

---

# 10. Responsibility Matrix

| Activity | Submitter | Release Authority | Reviewer | Accepting Authority |
|-----------|-----------|-------------------|----------|---------------------|
| Implementation | ✓ | | | |
| Candidate Freeze | ✓ | | | |
| Package Construction | ✓ | | | |
| Package Signing | | ✓ | | |
| Signature Verification | | | ✓ | |
| Replay | | | ✓ | |
| Hostile Testing | | | ✓ | |
| Evidence | Author | | Reviewer | |
| Verdict | | | ✓ | |
| Acceptance | | | | ✓ |

---

# 11. Conflict of Interest

Participants SHALL disclose conflicts of interest that could materially influence the review.

Examples include:

- financial interest
- employment relationship
- implementation ownership
- managerial authority
- undisclosed collaboration

Disclosure does not automatically invalidate a review.

Undisclosed conflicts may.

---

# 12. Reviewer Conduct

Independent reviewers SHALL:

- remain technically objective
- distinguish evidence from opinion
- identify uncertainty
- preserve reproducibility
- avoid exaggeration
- avoid speculation presented as evidence

Findings SHALL remain evidence-based.

---

# 13. Submitter Conduct

Submitters SHALL:

- cooperate with reviewers
- answer technical questions honestly
- disclose known limitations
- preserve candidate integrity
- avoid influencing reviewer conclusions

Review is evidence gathering.

It is not negotiation.

---

# 14. Acceptance Conduct

Acceptance decisions SHALL preserve historical review records.

A later acceptance SHALL NOT modify earlier technical findings.

Successor candidates receive successor reviews.

Previous reviews remain historical artifacts.

---

# 15. Role Transitions

Participants MAY change roles only between ceremonies.

Once review begins:

- candidate identity remains fixed;
- reviewer identity remains fixed unless formally transferred;
- release authority remains fixed;
- evidence ownership remains fixed.

Changes require documentation.

---

# 16. Multiple Independent Reviewers

Projects MAY employ multiple independent reviewers.

Each reviewer SHALL produce independent findings.

Reviewer reports MAY be merged only after each reviewer has completed an independent review.

Merged reports SHALL preserve attribution.

---

# 17. Organizational Independence

Independent review does not require organizational separation.

It requires technical independence.

Technical independence requires:

- freedom to report findings;
- independent execution;
- independent evidence;
- independent conclusions.

---

# 18. Normative Requirements

Conforming EVR-01 ceremonies SHALL:

- clearly identify every participant;
- preserve separation of duties;
- distinguish author evidence from reviewer evidence;
- prohibit reviewer modification by submitters;
- prohibit submitter approval of reviewer findings;
- preserve immutable review history;
- document authority boundaries;
- disclose material conflicts of interest.

---

# 19. Transition

Having defined the participants and their responsibilities, the next chapter specifies how an artifact becomes an immutable candidate suitable for independent verification.

Only after candidate freeze may the verification ceremony begin.
