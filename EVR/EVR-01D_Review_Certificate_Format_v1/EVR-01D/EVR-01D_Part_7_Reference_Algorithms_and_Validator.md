# EVR-01D --- Review Certificate Format v1

# Part 7 --- Reference Algorithms & Validator Behavior

**Status:** Candidate Draft

------------------------------------------------------------------------

# 1. Purpose

This document defines the normative reference algorithms for issuing and
verifying EVR-01D Review Certificates. These algorithms are
implementation neutral and prioritize deterministic behavior.

------------------------------------------------------------------------

# 2. Certificate Issuance Pipeline

``` text
Review Complete
      │
      ▼
Validate Review Package
      │
      ▼
Canonicalize Certificate Payload
      │
      ▼
Compute Payload Digest
      │
      ▼
Compute Artifact Root
      │
      ▼
Sign Canonical Payload
      │
      ▼
Issue Certificate
```

Implementations MUST abort issuance if any mandatory step fails.

------------------------------------------------------------------------

# 3. Reference Issuance Algorithm

``` python
def issue_certificate(review):
    validate_review(review)
    payload = canonicalize(review)
    payload_digest = sha256(payload)
    artifact_root = compute_artifact_root(review.manifest)
    signature = sign(payload)
    return build_certificate(
        payload_digest,
        artifact_root,
        signature,
    )
```

The pseudocode is informative. The ordering requirements are normative.

------------------------------------------------------------------------

# 4. Artifact Root Algorithm

Input:

-   Canonical artifact manifest

Algorithm:

1.  Verify manifest schema.
2.  Sort entries by path.
3.  Concatenate canonical entry bytes.
4.  Compute SHA-256 digest.
5.  Return lowercase hexadecimal digest.

Any change to a manifest entry SHALL produce a different artifact root.

------------------------------------------------------------------------

# 5. Payload Digest Algorithm

The payload digest SHALL be computed over the canonical certificate
excluding all signature values.

Implementations MUST NOT hash:

-   transport encoding
-   detached signatures
-   external metadata

Only the canonical payload participates in the digest.

------------------------------------------------------------------------

# 6. Signature Verification

Reference order:

1.  Canonicalize payload.
2.  Recompute payload digest.
3.  Compare embedded digest.
4.  Verify each signature.
5.  Reject if any required signature fails.

Failure SHALL terminate verification immediately.

------------------------------------------------------------------------

# 7. Validator State Machine

``` text
LOAD
 │
 ▼
SCHEMA
 │
 ▼
CANONICALIZE
 │
 ▼
DIGEST
 │
 ▼
ARTIFACT ROOT
 │
 ▼
SIGNATURES
 │
 ▼
LINEAGE
 │
 ▼
RESULT
```

Each state SHALL produce deterministic outputs.

------------------------------------------------------------------------

# 8. Result Object

Validators SHOULD return a structured result.

Example:

``` json
{
  "status":"VALID",
  "certificate_id":"EVRCERT-2026-000001",
  "checks":{
    "schema":true,
    "digest":true,
    "artifact_root":true,
    "signature":true,
    "lineage":true
  }
}
```

------------------------------------------------------------------------

# 9. Failure Taxonomy

Recommended error codes:

-   INVALID_SCHEMA
-   INVALID_DIGEST
-   INVALID_ARTIFACT_ROOT
-   INVALID_SIGNATURE
-   INVALID_LINEAGE
-   REVOKED
-   SUPERSEDED
-   UNSUPPORTED_VERSION
-   INTERNAL_ERROR

Error codes SHALL be stable across implementations.

------------------------------------------------------------------------

# 10. Replay Requirements

A conforming validator MUST be capable of reproducing identical
validation results from the same review package and certificate.

Inputs:

-   Review package
-   Certificate
-   Public keys
-   Canonicalization profile

Outputs:

-   Validation result
-   Error taxonomy
-   Evidence log

------------------------------------------------------------------------

# 11. Security Requirements

Validators MUST:

-   recompute every cryptographic claim
-   ignore unrecognized extensions unless marked critical
-   fail closed on parser ambiguity
-   reject duplicate keys
-   reject truncated manifests
-   verify every mandatory signature

------------------------------------------------------------------------

# 12. Conformance

A Level 4 EVR-01D implementation SHALL implement every algorithm in this
document or produce behavior demonstrably equivalent under deterministic
replay.
