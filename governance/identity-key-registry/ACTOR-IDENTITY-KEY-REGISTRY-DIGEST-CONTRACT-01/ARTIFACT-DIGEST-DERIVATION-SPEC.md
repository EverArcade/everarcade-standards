# EverArcade actor/key registry artifact digest contract v1

## Normative derivation

This contract applies only to `GOVERNANCE_ACTOR_IDENTITY` schema version 1 and `GOVERNANCE_VERIFICATION_KEY` schema version 1.

1. Validate the complete record against its active JSON Schema and this contract. Reject duplicate object keys, unknown fields, non-NFC strings, floating-point numbers, negative zero, and integers outside the interoperable range `[-9007199254740991, 9007199254740991]`.
2. Remove exactly the top-level `artifact_digest` member. No other member is removed or synthesized.
3. Serialize the resulting object using RFC 8785 JSON Canonicalization Scheme (JCS). UTF-8 is the byte encoding. Object keys use JCS lexicographic order. Array order is significant. No whitespace is emitted. Absent, `null`, empty, and explicit values remain distinct. Optional fields are never defaulted.
4. Select the exact ASCII domain string by record type:
   - `everarcade:governance:artifact-digest:GOVERNANCE_ACTOR_IDENTITY:v1`
   - `everarcade:governance:artifact-digest:GOVERNANCE_VERIFICATION_KEY:v1`
5. Hash `ASCII(domain) || 0x00 || UTF8(JCS(preimage))` with SHA-256.
6. Encode the result as lowercase hexadecimal prefixed with `sha256:`.

The NUL delimiter and the fixed, type-and-version-bound domains make concatenation unambiguous. The digest field is excluded only by this governed rule, eliminating self-reference. All schema-admitted fields other than `artifact_digest`, including metadata and nullable lifecycle links, are included. Secret input and EverArcade runtime services are neither used nor required.

## Verification

A verifier MUST repeat all validation and derivation steps and compare the 64 lowercase hexadecimal digits in constant time where practical. A record with a missing digest, an incorrect digest, an unknown field, a duplicate key, a non-NFC string, or an inapplicable domain MUST be rejected.

## Algorithm agility

This is contract version 1 and admits only SHA-256 without truncation. A hash, canonicalization, domain, or schema-version change requires a new governed contract version and explicit registry migration; silent negotiation is prohibited.
