# EVR-01D --- Review Certificate Format v1

## Part 2 --- Certificate Object Model & Lifecycle

**Status:** Candidate Draft

------------------------------------------------------------------------

# 9. Certificate Object Model

A Review Certificate SHALL consist of the following logical sections:

1.  Identity
2.  Subject
3.  Review Metadata
4.  Evidence Binding
5.  Verdict
6.  Signatures
7.  Lineage
8.  Extensions

``` text
ReviewCertificate
├── identity
├── subject
├── review
├── evidence
├── verdict
├── signatures
├── lineage
└── extensions
```

------------------------------------------------------------------------

# 10. Identity Section

Required fields:

  Field            Required   Description
  ---------------- ---------- ----------------------------
  certificate_id   YES        Globally unique identifier
  version          YES        EVR certificate version
  issued_at        YES        RFC3339 timestamp
  issuer           YES        Reviewer identity
  schema_version   YES        Schema version

Identity fields MUST remain immutable.

------------------------------------------------------------------------

# 11. Subject Section

The certificate SHALL identify exactly one review target.

Required fields:

-   repository
-   commit
-   artifact_identifier
-   artifact_type
-   review_scope

Example:

``` json
{
  "repository":"EverArcade/everarcade-authority",
  "commit":"3fa19d2...",
  "artifact_identifier":"EVL-04",
  "artifact_type":"verification-package"
}
```

------------------------------------------------------------------------

# 12. Review Metadata

Review metadata binds the certificate to the performed review.

Required:

-   review_id
-   reviewer_id
-   review_started
-   review_completed
-   methodology
-   toolchain
-   protocol_version

------------------------------------------------------------------------

# 13. Evidence Binding

The certificate MUST cryptographically bind:

-   package_digest
-   artifact_manifest_digest
-   artifact_root
-   canonicalization_profile

Validation MUST recompute these values rather than trusting embedded
claims.

------------------------------------------------------------------------

# 14. Verdict Model

Permitted verdicts:

-   PASS
-   PASS_WITH_DEBT
-   PASS_WITH_CONDITIONS
-   FAIL
-   BLOCKED

Blocking conditions MUST be enumerated and machine-readable.

------------------------------------------------------------------------

# 15. Signature Model

Certificates MAY contain multiple signatures.

Minimum required:

-   reviewer signature

Optional:

-   organization signature
-   release authority signature
-   timestamp authority signature

Signatures SHALL cover the canonical serialized certificate payload.

------------------------------------------------------------------------

# 16. Lifecycle

``` text
DRAFT
  │
ISSUED
  ├──► SUPERSEDED
  ├──► REVOKED
  └──► ARCHIVED
```

Lifecycle transitions are append-only events. No implementation SHALL
modify an issued certificate in place.

------------------------------------------------------------------------

# 17. Supersession

A superseding certificate MUST include:

-   predecessor_certificate_id
-   supersession_reason
-   replacement_certificate_id

Consumers SHOULD prefer the newest non-revoked certificate in a lineage.

------------------------------------------------------------------------

# 18. Revocation

Revocation invalidates trust in a certificate but SHALL NOT erase it.

Required revocation metadata:

-   revoked_at
-   revoked_by
-   reason
-   replacement (optional)

Historical certificates remain verifiable for audit purposes.
