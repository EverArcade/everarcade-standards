# EVR-01D --- Review Certificate Format v1

## Part 1 --- Foundation Specification

> **Status:** Candidate Draft\
> **Standard:** EVR-01D\
> **Depends on:** EVR-01, EVR-01A, EVR-01B, EVR-01C

------------------------------------------------------------------------

# 1. Purpose

EVR-01D defines the canonical **Review Certificate** for the EverArcade
Independent Verification framework.

A Review Certificate is a cryptographically signed object that binds:

-   a review
-   its evidence package
-   its verdict
-   the reviewed target
-   reviewer identity
-   certificate lineage

into one immutable verification artifact.

Unlike the review package itself, the certificate is intended to be
portable, discoverable, indexable, and independently verifiable.

------------------------------------------------------------------------

# 2. Goals

The certificate MUST:

-   be deterministic
-   be content-addressed
-   support multiple signatures
-   support replay verification
-   support supersession
-   support revocation
-   remain immutable once issued

------------------------------------------------------------------------

# 3. Scope

This specification defines:

-   certificate object model
-   required metadata
-   identity rules
-   canonical serialization
-   digest binding
-   artifact-root binding
-   signature requirements
-   lifecycle

This specification does **not** define transparency logs (EVR-01E).

------------------------------------------------------------------------

# 4. Normative Language

The key words MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted
as described in RFC 2119.

------------------------------------------------------------------------

# 5. Object Model

    Review
        │
        ▼
    Review Package
        │
        ▼
    Artifact Manifest
        │
        ▼
    Artifact Root
        │
        ▼
    Review Certificate
        │
        ▼
    Reviewer Signature(s)

------------------------------------------------------------------------

# 6. Certificate Identity

Each certificate SHALL contain:

-   certificate_id
-   review_id
-   package_digest
-   artifact_root
-   issued_at
-   reviewer
-   verdict

Certificate IDs MUST be globally unique.

Recommended format:

    EVRCERT-2026-00000001

------------------------------------------------------------------------

# 7. Certificate Immutability

A Review Certificate MUST NEVER be modified after issuance.

Corrections SHALL be represented using:

-   supersession
-   revocation

Never in-place edits.

------------------------------------------------------------------------

# 8. Conformance

An implementation conforms to EVR-01D if it:

1.  Produces canonical certificates.
2.  Validates all mandatory fields.
3.  Verifies signatures.
4.  Rejects malformed certificates.
5.  Preserves immutable certificate history.
