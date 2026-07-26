# EVR-01D --- Review Certificate Format v1

# Part 8 --- Repository Package, Release Guidance & Conformance Checklist

**Status:** Candidate Draft

------------------------------------------------------------------------

# 1. Repository Layout

``` text
EVR-01D/
├── README.md
├── CHANGELOG.md
├── RELEASE-NOTES.md
├── EVR-01D_Review_Certificate_Format_v1.md
├── schema/
├── examples/
├── fixtures/
├── tools/
└── tests/
```

Every published release SHOULD include checksums for all distributed
artifacts.

------------------------------------------------------------------------

# 2. README Requirements

The repository README SHOULD describe:

-   Purpose
-   Scope
-   Normative dependencies
-   Supported schema versions
-   Validation workflow
-   Conformance levels
-   Release process

------------------------------------------------------------------------

# 3. CHANGELOG Requirements

Every release SHALL record:

-   Version
-   Date
-   Summary of normative changes
-   Breaking changes
-   Schema additions
-   Security fixes

------------------------------------------------------------------------

# 4. RELEASE-NOTES

Release notes SHOULD distinguish:

-   Editorial changes
-   Schema changes
-   Algorithm changes
-   Security changes
-   Compatibility notes

------------------------------------------------------------------------

# 5. Package Manifest

A package manifest SHOULD enumerate every distributed file with:

-   relative path
-   SHA-256
-   byte length
-   media type

Consumers SHOULD verify the manifest before processing package contents.

------------------------------------------------------------------------

# 6. Versioning Policy

EVR-01D follows semantic versioning.

Major: - incompatible schema changes

Minor: - backwards-compatible additions

Patch: - editorial fixes - examples - clarifications

------------------------------------------------------------------------

# 7. Extension Model

Implementations MAY include extension objects.

Extensions SHALL:

-   use namespaced identifiers
-   avoid redefining core semantics
-   preserve deterministic serialization

Unknown non-critical extensions MAY be ignored.

Unknown critical extensions MUST cause validation failure.

------------------------------------------------------------------------

# 8. Migration Guidance

When introducing a new certificate version:

1.  Publish the new schema.
2.  Preserve prior schemas.
3.  Provide migration documentation.
4.  Maintain deterministic replay for historical certificates.

Previously issued certificates SHALL remain valid under their declared
version.

------------------------------------------------------------------------

# 9. Conformance Checklist

A complete EVR-01D implementation SHALL:

-   Validate JSON schema.
-   Reject duplicate keys.
-   Canonicalize payloads.
-   Recompute payload digests.
-   Recompute artifact roots.
-   Verify mandatory signatures.
-   Evaluate lineage state.
-   Reject hostile fixtures.
-   Produce deterministic validation results.
-   Preserve replay compatibility.

------------------------------------------------------------------------

# 10. Relationship to the EVR Suite

EVR-01: Independent Review Protocol

EVR-01A: Verification Record Schema

EVR-01B: Verification Package Layout

EVR-01C: Review Artifact Schemas

EVR-01D: Review Certificate Format

EVR-01E (planned): Verification Transparency Log & Registry

------------------------------------------------------------------------

# 11. Completion Criteria

An implementation claiming EVR-01D support SHOULD ship:

-   certificate schema
-   signature schema
-   artifact manifest schema
-   lineage schema
-   anchor schema
-   validator
-   hostile fixture corpus
-   canonical examples
-   documentation

Together these components provide a portable, deterministic, and
cryptographically verifiable certificate format for EverArcade
independent review.
