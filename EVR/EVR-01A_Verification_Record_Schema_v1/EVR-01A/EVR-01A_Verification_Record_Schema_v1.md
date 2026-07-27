# EVR-01A
# EverArcade Verification Record Schema
## Version 1.0 Candidate

**Status:** Candidate Standard  
**Category:** Normative  
**Identifier:** EVR-01A  
**Parent Standard:** EVR-01  
**Schema Version:** `1.0.0-candidate.1`

---

# 1. Purpose

EVR-01A defines the canonical machine-readable verification record produced by an EverArcade Independent Verification Ceremony.

The record binds the ceremony, immutable candidate, verification package, signing authority, reviewer, scope, executed stages, evidence, findings, residuals, conditions, verdict, acceptance state, reports, and lineage.

The JSON record supplements the human-readable EVR-01 reports. It does not replace them.

# 2. Canonical Representation

An EVR-01A record SHALL be UTF-8 JSON whose top-level value is an object.

Writers SHALL NOT emit duplicate keys. Consumers SHALL reject duplicate keys before schema validation.

# 3. Media Type

```text
application/vnd.everarcade.evr-verification-record+json;version=1
```

# 4. Schema Identity

```text
https://standards.everarcade.org/evr/evr-01a/v1/evr-verification-record.schema.json
```

Every record SHALL declare:

```json
{
  "record_type": "everarcade.evr-verification-record",
  "schema_version": "1.0.0-candidate.1"
}
```

# 5. Required Top-Level Fields

- `record_type`
- `schema_version`
- `review_id`
- `ceremony`
- `candidate`
- `package`
- `reviewer`
- `scope`
- `verification`
- `evidence`
- `findings`
- `residuals`
- `conditions`
- `verdict`
- `acceptance`
- `reports`
- `lineage`
- `created_at`

# 6. Review Identity

`review_id` SHALL be globally unique within the issuing verification authority.

Recommended form:

```text
EVR-YYYY-NNNNNN
```

# 7. Candidate Identity

The candidate object SHALL identify exactly one immutable candidate. At least one content identity SHALL be present.

Permitted Version 1 identity algorithms are:

- `sha256`
- `git-commit`
- `git-tree`
- `evr-sha256`

A mutable branch name SHALL NOT be the sole identity.

# 8. Package and Signing

The package object SHALL identify the exact package reviewed, its checksum manifest, digest, class, version, layout version, and signing state.

A `SIGNED` package SHALL identify the authority, key ID, algorithm, signature artifact, and successful verification.

# 9. Reviewer Independence

The reviewer object SHALL contain an independence declaration and a list of material conflicts. An empty list represents no disclosed material conflict.

# 10. Verification Stages

Each stage SHALL identify its type, whether it was required, status, procedure or commands, and evidence references.

Stage statuses are:

- `PASS`
- `FAIL`
- `BLOCKED`
- `NOT_RUN`
- `NOT_APPLICABLE`

A passing verdict SHALL NOT coexist with a required stage marked `FAIL`, `BLOCKED`, or `NOT_RUN`.

# 11. Evidence

Every evidence object SHALL identify its producer, evidence class, candidate binding, observation, creation time, and durable artifacts.

Evidence classes are:

- `SUBMITTER`
- `REVIEWER`
- `ACCEPTANCE`
- `HISTORICAL`

# 12. Findings

Finding categories are:

- `OBSERVATION`
- `DEFECT`
- `NONCONFORMANCE`
- `SECURITY`
- `REPRODUCIBILITY`
- `DOCUMENTATION`

Severities are `INFO`, `LOW`, `MODERATE`, `HIGH`, and `CRITICAL`.

# 13. Residuals and Conditions

`PASS_WITH_DEBT` SHALL include at least one residual.

`PASS_WITH_CONDITIONS` SHALL include at least one condition.

Conditions SHALL state a measurable requirement and whether it blocks acceptance.

# 14. Verdicts

Canonical verdicts are:

- `PASS`
- `PASS_WITH_DEBT`
- `PASS_WITH_CONDITIONS`
- `FAIL`
- `BLOCKED`

The verdict SHALL bind to the candidate and cite reviewer evidence.

# 15. Acceptance

Acceptance is separate from verification. Acceptance states are:

- `NOT_EVALUATED`
- `PENDING`
- `ACCEPTED`
- `ACCEPTED_WITH_CONDITIONS`
- `REJECTED`

A technical PASS does not imply organizational acceptance.

# 16. Reports

The record SHALL reference the five EVR-01 reports:

- `CEREMONY-REPORT.md`
- `VERIFICATION-REPORT.md`
- `INDEPENDENT-EVIDENCE.md`
- `RELEASE-RECORD.md`
- `VERDICT.md`

# 17. Validation Layers

Conformance requires:

1. strict JSON parsing with duplicate-key rejection;
2. JSON Schema validation;
3. semantic validation;
4. referenced artifact existence checks;
5. digest recomputation;
6. signature verification where required.

Schema validation alone does not establish EVR-01A conformance.

# 18. Extensions

Extension fields SHALL be placed in the top-level `extensions` object. Extensions SHALL NOT redefine core field meaning.

# 19. Security

Consumers SHALL reject duplicate keys, recompute digests, verify signatures, preserve original record bytes, and never execute embedded commands solely because they appear in a record.

# 20. Guiding Principle

The human-readable reports explain the ceremony. The machine-readable record binds the ceremony. Neither replaces the evidence.

**Verification is the process by which claims become evidence.**
