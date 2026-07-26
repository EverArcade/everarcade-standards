# EVR-01D --- Review Certificate Format v1

# Part 6 --- Hostile Fixture Suite & Negative Conformance

**Status:** Candidate Draft

------------------------------------------------------------------------

# 1. Purpose

This document defines the hostile fixture corpus for EVR-01D.

A hostile fixture is an intentionally malformed Review Certificate that
every conforming validator MUST reject for the specified reason.

Hostile fixtures SHALL be deterministic and replayable.

------------------------------------------------------------------------

# 2. Fixture Layout

``` text
fixtures/
├── valid/
│   ├── pass.json
│   ├── pass_with_debt.json
│   ├── fail.json
│   └── revoked.json
└── invalid/
    ├── duplicate_keys.json
    ├── invalid_digest.json
    ├── invalid_signature.json
    ├── wrong_artifact_root.json
    ├── unsupported_version.json
    ├── malformed_timestamp.json
    ├── missing_required_field.json
    ├── duplicate_artifact.json
    ├── bad_lineage.json
    ├── revoked_without_record.json
    └── superseded_cycle.json
```

------------------------------------------------------------------------

# 3. Hostile 001 --- Duplicate Object Keys

### Description

The canonical payload contains duplicate JSON object members.

### Expected Result

    INVALID_SCHEMA

Implementations MUST reject duplicate keys before canonicalization.

------------------------------------------------------------------------

# 4. Hostile 002 --- Invalid Payload Digest

The embedded payload digest does not match the recomputed digest.

Expected result:

    INVALID_DIGEST

Validators MUST recompute the digest independently.

------------------------------------------------------------------------

# 5. Hostile 003 --- Invalid Signature

The signature does not verify against the canonical payload.

Expected result:

    INVALID_SIGNATURE

------------------------------------------------------------------------

# 6. Hostile 004 --- Wrong Artifact Root

The certificate binds to an artifact_root that does not correspond to
the artifact manifest.

Expected result:

    INVALID_ARTIFACT_ROOT

------------------------------------------------------------------------

# 7. Hostile 005 --- Missing Required Field

Example:

``` json
{
  "review_id":"EVR-04"
}
```

Missing:

-   certificate_id
-   verdict
-   signatures
-   artifact_root

Expected:

    INVALID_SCHEMA

------------------------------------------------------------------------

# 8. Hostile 006 --- Unsupported Version

Certificate advertises an unknown schema version.

Expected:

    UNSUPPORTED_VERSION

------------------------------------------------------------------------

# 9. Hostile 007 --- Malformed Timestamp

issued_at is not RFC3339 compliant.

Expected:

    INVALID_SCHEMA

------------------------------------------------------------------------

# 10. Hostile 008 --- Duplicate Artifact Entries

Artifact manifest contains duplicate paths or duplicate content hashes.

Expected:

    INVALID_ARTIFACT_MANIFEST

------------------------------------------------------------------------

# 11. Hostile 009 --- Revoked Without Revocation Record

Lifecycle state indicates "revoked" but no revocation metadata is
present.

Expected:

    INVALID_LINEAGE

------------------------------------------------------------------------

# 12. Hostile 010 --- Supersession Cycle

Certificate A supersedes B while B supersedes A.

Expected:

    INVALID_LINEAGE

Validators MUST detect cycles in certificate lineage.

------------------------------------------------------------------------

# 13. Validation Matrix

  Fixture                  Expected Result
  ------------------------ ---------------------------
  duplicate_keys           INVALID_SCHEMA
  invalid_digest           INVALID_DIGEST
  invalid_signature        INVALID_SIGNATURE
  wrong_artifact_root      INVALID_ARTIFACT_ROOT
  unsupported_version      UNSUPPORTED_VERSION
  malformed_timestamp      INVALID_SCHEMA
  missing_required_field   INVALID_SCHEMA
  duplicate_artifact       INVALID_ARTIFACT_MANIFEST
  revoked_without_record   INVALID_LINEAGE
  superseded_cycle         INVALID_LINEAGE

------------------------------------------------------------------------

# 14. Conformance Requirements

A Level 4 EVR-01D implementation SHALL:

-   Reject every hostile fixture.
-   Produce the expected validation outcome.
-   Preserve deterministic replay of every failure.
-   Never silently accept malformed certificates.
