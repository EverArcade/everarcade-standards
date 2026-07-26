# EVR-01C
# EverArcade Review Artifact Schemas
## Version 1.0 Candidate

**Status:** Candidate Standard  
**Category:** Normative  
**Identifier:** EVR-01C  
**Parent Standard:** EVR-01  
**Companion Standards:** EVR-01A, EVR-01B  
**Version:** `1.0.0-candidate.1`

---

# 1. Purpose

EVR-01C defines the canonical machine-readable artifact types produced by an EverArcade Independent Verification Ceremony. EVR-01A defines the aggregate Verification Record. EVR-01B defines the Verification Package layout. EVR-01C decomposes the review into independently addressable protocol objects.

Each artifact is typed, versioned, immutable after issuance, independently hashable, independently referenceable, suitable for signing, and suitable for transport or content-addressed storage.

# 2. Common Envelope

Every artifact SHALL contain `artifact_type`, `schema_version`, `artifact_id`, `review_id`, `candidate_id`, `created_at`, and `producer`. It MAY contain `supersedes_artifact_id` and `extensions`.

Artifact identifiers are logical identities. Content identity SHALL be established by hashing canonical serialized bytes or the exact stored bytes under the package policy.

# 3. Canonical Artifact Types

Version 1 defines: `review-summary`, `ceremony`, `environment`, `evidence`, `finding`, `condition`, `residual`, `metrics`, `verdict`, `signature-record`, and `verification-record`.

Each artifact SHALL validate against its dedicated schema.

# 4. Artifact Semantics

- A **review-summary** provides the executive result and next action but does not replace the verdict.
- A **ceremony** records scope, acceptance criteria, stages, timing, and deviations.
- An **environment** records the execution environment needed for reproduction.
- An **evidence** artifact records one independently reproducible observation.
- A **finding** records one classified review finding.
- A **condition** records one mandatory acceptance or promotion condition.
- A **residual** records one remaining uncertainty, limitation, or debt item.
- A **metrics** artifact records independently measured values and evidence.
- A **verdict** is the canonical technical conclusion.
- A **signature-record** records cryptographic state over another artifact.
- A **verification-record** indexes the complete artifact suite without duplicating child objects.

# 5. Verdict Classes

The canonical verdict classes are `PASS`, `PASS_WITH_DEBT`, `PASS_WITH_CONDITIONS`, `FAIL`, and `BLOCKED`.

# 6. Artifact References

Cross-artifact references SHALL include `artifact_id` and `artifact_type`. Published references SHOULD also include a digest and package-relative path.

# 7. Cross-Artifact Constraints

The following rules are normative:

- all artifacts in one suite SHALL share one `review_id`;
- all candidate-bound artifacts SHALL share one `candidate_id`;
- all references SHALL resolve;
- referenced artifact types SHALL match;
- verdict evidence references SHALL resolve to evidence artifacts;
- `PASS_WITH_CONDITIONS` SHALL reference at least one condition;
- `PASS_WITH_DEBT` SHALL reference at least one residual;
- `PASS` SHALL NOT reference an open blocking condition;
- verified signature records SHALL reference existing artifacts;
- the verification record SHALL contain no duplicate child references.

# 8. Serialization

Artifacts SHALL be UTF-8 JSON. Duplicate keys are prohibited and SHALL be rejected before schema validation. Deterministic serialization SHOULD be used where content identity depends on bytes.

# 9. Extensions

Extensions SHALL appear only in `extensions`, use stable namespaces, and SHALL NOT redefine core semantics.

# 10. Security

Consumers SHALL reject duplicate keys, unresolved references, type mismatches, and identity mismatches. Consumers SHALL recompute digests, independently verify signatures, preserve original bytes, and avoid automatically executing embedded commands.

# 11. Conformance

A suite conforms only when every artifact validates, all references resolve, review and candidate identities agree, semantic verdict constraints pass, declared digests recompute, signatures marked verified actually verify, and the verification record indexes the complete suite.

# 12. Guiding Principle

EVR-01C turns review outputs into protocol objects. The ceremony remains human-auditable. The evidence becomes machine-addressable. The verdict becomes independently verifiable.
