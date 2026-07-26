# EVR-01D --- Review Certificate Format v1

# Part 3 --- Canonical Serialization, Cryptographic Binding & Validation

**Status:** Candidate Draft

------------------------------------------------------------------------

# 19. Canonical Serialization

Before any digest or signature is computed, the certificate payload
SHALL be serialized using the canonical JSON profile defined by the EVR
standards.

Implementations MUST:

-   Reject duplicate object keys.
-   Preserve array order.
-   Sort object members deterministically.
-   Emit UTF-8.
-   Produce byte-identical output for identical logical objects.

Signatures SHALL cover the canonical byte stream only.

------------------------------------------------------------------------

# 20. Payload Digest

Every certificate SHALL contain a payload digest representing the
canonical certificate payload excluding the signature block.

Required fields:

-   algorithm
-   digest

Example:

``` json
{
  "algorithm":"sha256",
  "digest":"5f5d4f7c..."
}
```

Consumers MUST recompute the digest and compare it byte-for-byte.

------------------------------------------------------------------------

# 21. Artifact Manifest Binding

Certificates do not directly trust a review package.

Instead they bind to an immutable Artifact Manifest which lists every
artifact contained in the review package.

Each manifest entry SHALL contain:

-   path
-   media_type
-   byte_length
-   sha256

Missing or additional artifacts SHALL invalidate the certificate.

------------------------------------------------------------------------

# 22. Artifact Root

The artifact root is the deterministic digest over the complete
manifest.

Reference algorithm:

1.  Canonicalize manifest.
2.  Compute digest of each entry.
3.  Sort entries lexicographically.
4.  Compute root digest.

The artifact_root field SHALL uniquely identify the reviewed evidence
package.

------------------------------------------------------------------------

# 23. Signature Processing

Validation order:

1.  Validate schema.
2.  Canonicalize payload.
3.  Recompute payload digest.
4.  Recompute artifact root.
5.  Verify each signature.
6.  Evaluate lifecycle state.
7.  Produce verification result.

Implementations MUST fail closed.

------------------------------------------------------------------------

# 24. Signature Profiles

The following algorithms are RECOMMENDED:

-   Ed25519
-   Minisign (Ed25519 profile)
-   Future extension algorithms via capability negotiation.

Each signature SHALL identify:

-   algorithm
-   key identifier
-   signature value

------------------------------------------------------------------------

# 25. Validation Outcomes

Validators SHALL return one of:

-   VALID
-   INVALID_SCHEMA
-   INVALID_DIGEST
-   INVALID_ARTIFACT_ROOT
-   INVALID_SIGNATURE
-   REVOKED
-   SUPERSEDED
-   UNSUPPORTED_VERSION

Error reporting SHOULD preserve enough detail for deterministic replay.

------------------------------------------------------------------------

# 26. Security Considerations

Implementations MUST NOT:

-   trust embedded digests
-   trust embedded counts
-   skip canonicalization
-   silently ignore duplicate keys
-   ignore failed signatures

Every cryptographic assertion SHALL be independently recomputed.

------------------------------------------------------------------------

# 27. Conformance Classes

Level 1: - Schema validation

Level 2: - Canonical serialization - Digest recomputation

Level 3: - Artifact-root recomputation

Level 4: - Full cryptographic verification - Lifecycle validation -
Multi-signature verification

Only Level 4 implementations may claim complete EVR-01D conformance.
