# EVR-01D Review Certificate Format v1

Status: Release Candidate
Version: 1.0.0-rc.1
Normative language: RFC 2119 terms are normative.

## 1. Purpose and scope

An EVR Review Certificate is the portable, immutable, signed result object for
an EVR review. Review execution produces evidence; EVR-01B packages that
evidence; EVR-01C describes individual artifacts; EVR-01D binds the subject,
evidence, verdict, and signatures.

A certificate is distinct from a review execution, package, artifact,
organizational acceptance, release approval, transparency publication, and
ledger anchor. A technically valid certificate, including one with `FAIL` or
`BLOCKED`, MUST NOT imply Labs acceptance, World Factory admission, Authority
trust, marketplace publication, or production approval.

## 2. Terms

- **certificate**: the complete envelope.
- **payload**: the immutable object covered by every certificate signature.
- **issuer**: software or party constructing an envelope.
- **reviewer**: the independent party responsible for the technical verdict.
- **subject**: the exact immutable object reviewed.
- **artifact manifest/root**: the enumerated evidence set and its derived root.
- **payload digest**: SHA-256 over canonical payload bytes.
- **signature**: authenticated binding of signer role to canonical payload.
- **lineage**: predecessor/successor references that preserve history.
- **supersession**: replacement without deletion of the predecessor.
- **revocation**: authenticated withdrawal of active reliance.
- **anchor**: an external timestamp or ledger reference, never a signature.
- **validation result**: a structured outcome from the normative algorithm.
- **critical extension**: an extension a verifier must understand to validate.

## 3. Object model and signed boundary

The envelope members are:

```json
{
  "standard": "EVR-01D",
  "version": "1.0.0-rc.1",
  "certificate_id": "EVRCERT-REFERENCE-01",
  "payload": {},
  "payload_canonical": "{}",
  "payload_digest": {
    "algorithm": "sha256",
    "value": "618f7f8e37a413b896489f16163f27493f77019c673461d4f8317989158d67d4"
  },
  "signatures": [],
  "anchors": [],
  "extensions": {}
}
```

`payload` is the sole signed object. `payload_canonical` MUST exactly equal its
EVR-CANONICAL-JSON-v1 representation. `payload_digest` MUST equal SHA-256 of
those UTF-8 bytes. Signatures MUST cover those same bytes. Anchors and
extensions are outside the signature boundary; a critical extension therefore
MUST be understood and validated independently.

## 4. Certificate and subject identity

`certificate_id` is an assigned immutable identifier matching
`^EVRCERT-[A-Z0-9._-]{3,96}$`; it is not content identity. Producers MUST avoid
reuse. A collision with different payload bytes MUST fail registry admission.

The subject type is one of `REPOSITORY`, `COMMIT`, `RELEASE`, `PACKAGE`,
`ARTIFACT_SET`, `STANDARD_CANDIDATE`, `WORLD_PACKAGE`, or `OTHER`.
Class-dependent bindings are mandatory:

| Type | Required immutable bindings |
| --- | --- |
| REPOSITORY / COMMIT | repository, commit, tree |
| RELEASE | repository, commit, release |
| PACKAGE | package_digest, manifest_digest |
| ARTIFACT_SET | artifact_root, manifest_digest |
| STANDARD_CANDIDATE | repository, commit, tree, standard_id |
| WORLD_PACKAGE | package_digest, manifest_digest, world_id |
| OTHER | content_digest |

A branch, mutable URL, display name, or certificate ID alone is insufficient.
Validators MUST recompute supplied content bindings when corresponding bytes are
available. Replaying a signed certificate against another subject invalidates
the signature.

## 5. Review and evidence binding

The payload binds `review_id`, EVR protocol version, reviewer identity, start
and completion times, methodology, exact toolchain, environment, EVR-01B
package identity/digest, EVR-01C artifact-manifest digest, artifact root, and
each artifact entry. Review completion MUST NOT precede start.

Package identity, artifact identity, review identity, and certificate identity
remain distinct. Existing EVR-01A through EVR-01C terms are reused; EVR-01D
does not create aliases for them.

## 6. Verdict semantics

The closed verdict set is `PASS`, `PASS_WITH_DEBT`, `PASS_WITH_CONDITIONS`,
`FAIL`, and `BLOCKED`.

- `PASS` MUST have no debt and no unresolved blocking condition.
- `PASS_WITH_DEBT` MUST enumerate at least one debt item and MUST NOT mix
  condition semantics into that list.
- `PASS_WITH_CONDITIONS` MUST enumerate conditions. A certificate can truthfully
  record blocking conditions; such a result is not acceptance eligibility.
- `FAIL` MUST enumerate at least one blocking finding.
- `BLOCKED` MUST contain a non-empty blocking reason.

A failing review can be a valid certificate. Certificate validity answers
whether the record is authentic and well formed, not whether its subject passed.

## 7. Canonical JSON and payload digest

EVR-CANONICAL-JSON-v1 is the deterministic profile already used by the
Candidate EVR stack and made explicit here:

1. Input MUST be valid UTF-8 JSON.
2. Duplicate keys at any depth MUST be rejected before ordinary parsing.
3. Object keys MUST be sorted by Unicode code-point order.
4. Arrays preserve source order.
5. No insignificant whitespace is emitted.
6. Strings use JSON escaping with Unicode characters emitted as UTF-8.
7. This version supports integers only; fractional, exponential, NaN, and
   infinity forms MUST be rejected.

The digest input is exactly `canonical_bytes(payload)`. Nothing inside payload
is excluded. The algorithm is SHA-256 and the representation is 64 lowercase
hexadecimal characters. Other algorithms require a successor version.

## 8. Artifact manifest and root

Every entry binds artifact ID, normalized relative POSIX path, media type, byte
length, SHA-256 digest, and fixture/package bytes. Paths MUST be non-empty,
relative, slash-delimited, normalized, and free of `.`/`..`, backslashes,
absolute roots, traversal, and collisions. Paths and artifact IDs MUST be
unique.

Validators MUST decode or load the actual artifact bytes, recompute byte length
and SHA-256, and reject missing, extra, truncated, or substituted artifacts.
`entry_count` is recomputed and never trusted.

The root input is the EVR canonical JSON array of complete entries ordered by
the UTF-8 bytes of normalized `path`. The artifact root is SHA-256 of that
array. Empty manifests are invalid in v1. `manifest_digest` is SHA-256 over the
complete manifest excluding only `manifest_digest` itself.

## 9. Signature model

The implemented profile is `ED25519-RAW-v1`. The signed bytes are the exact
canonical payload bytes. A record binds profile, role, signer identity, key ID,
payload digest, and Base64 signature.

Every certificate requires a valid `REVIEWER` signature. The
`REVIEWER_AND_RELEASE_AUTHORITY` policy additionally requires a valid
`RELEASE_AUTHORITY` signature. `REVIEW_ORGANIZATION` is optional. Every
signature in a required set MUST verify; role/key mismatches fail. Signature
order is informative, but duplicate `(key_id, role)` pairs fail.

Key resolution is a verifier trust input, not candidate assertion. Unsupported
profiles fail closed. Minisign is not advertised in this release candidate
because the envelope does not implement it.

## 10. Anchors

XRPL and Xahau anchor envelopes are implemented as structural records. An
anchor declares network, identifier, target type, and digest. This release
candidate accepts anchors over `PAYLOAD_DIGEST`; an incorrect target or
unsupported network returns `ANCHOR_UNVERIFIED`. Network confirmation is
outside the offline conformance class and produces a warning.

An anchor never replaces a certificate signature. Later profiles may anchor a
complete certificate digest, transparency-log root, or another explicitly
typed digest without redefining this rule.

## 11. Lifecycle and lineage

Payload lifecycle states are `ISSUED`, `SUPERSEDED`, `REVOKED`, and `ARCHIVED`.
Issued certificates are immutable.

Supersession MUST identify a successor; an active certificate MUST NOT claim a
successor. A successor SHOULD identify its predecessor. Registry validation
MUST reject missing references, cycles, contradictory states, and impossible
time ordering.

Revocation MUST record time, revoking authority, reason, authorization result,
and optional replacement. Revocation before issuance or by an unauthorized
party fails. A revoked certificate remains historically valid but returns the
structured state `REVOKED`. Local deletion never edits lifecycle history.

## 12. Extensions

Extension names are reverse-domain-style namespaces. Each envelope has
`critical` and `value`. Unknown non-critical extensions MAY be ignored. Unknown
critical extensions MUST return `UNKNOWN_CRITICAL_EXTENSION`. Extensions MUST
NOT redefine subject, verdict, digest, signature, or lifecycle semantics.

## 13. Normative validation algorithm

A complete validator MUST execute, in order:

1. Load raw bytes and reject malformed UTF-8/JSON or duplicate keys.
2. Validate the declared version and Draft 2020-12 schema offline.
3. Recompute and compare canonical payload text and payload digest.
4. Validate class-dependent subject bindings.
5. Decode artifact bytes; recompute entry digests, sizes, count, manifest
   digest, and artifact root.
6. Enforce verdict semantics.
7. Reject unknown critical extensions.
8. Validate anchors without treating them as signatures.
9. Resolve trusted keys and cryptographically verify every required signature.
10. Validate lifecycle, revocation, and lineage.
11. Emit a structured validation result.

No candidate-supplied success flag, total, digest, root, or verification status
may replace recomputation.

## 14. Failure taxonomy

The normative codes are `VALID`, `INVALID_JSON`, `DUPLICATE_JSON_KEY`,
`INVALID_SCHEMA`, `UNSUPPORTED_VERSION`, `NON_CANONICAL_PAYLOAD`,
`INVALID_PAYLOAD_DIGEST`, `INVALID_ARTIFACT_MANIFEST`,
`INVALID_ARTIFACT_ROOT`, `MISSING_REQUIRED_SIGNATURE`, `INVALID_SIGNATURE`,
`UNSUPPORTED_SIGNATURE_PROFILE`, `INVALID_VERDICT`, `INVALID_LINEAGE`,
`REVOKED`, `SUPERSEDED`, `UNKNOWN_CRITICAL_EXTENSION`, `ANCHOR_UNVERIFIED`,
and `INTERNAL_ERROR`.

The validator emits the first failure in the normative sequence.
`REVOKED`/`SUPERSEDED` describe valid terminal records. `INTERNAL_ERROR` is a
defensive implementation boundary and MUST NOT be treated as subject failure.

## 15. Security considerations

Implementers MUST account for parser differentials, duplicate keys, invalid
Unicode, digest and manifest substitution, truncation, path collisions,
artifact omission, attacker-supplied totals, signature and signer-role
confusion, stale certificate replay, lineage cycles, revocation spoofing,
anchor substitution, unknown critical extensions, algorithm downgrade, and
cross-subject replay. Key registries and network anchor sources are independent
trust inputs. Test keys shipped here are public and MUST NOT be trusted.

## 16. Conformance classes

| Class | Executed scope |
| --- | --- |
| 1 — Schema | Raw parsing, Draft 2020-12 schema, local reference resolution |
| 2 — Canonicalization | Class 1 plus canonical payload and digest |
| 3 — Artifact | Class 2 plus manifest bytes, identities, and root |
| 4 — Signature/Lifecycle | Class 3 plus signatures, verdict, anchors, lineage |
| 5 — Complete | All prior classes, all fixtures, deterministic replay, package integrity |

Only Class 5 may claim complete EVR-01D conformance. Documentary behavior not
executed by the reference implementation is not counted.

## 17. Cross-standard and future integration

EVR-01 defines ceremony roles; EVR-01A defines verification records; EVR-01B
defines package identity/layout; EVR-01C defines artifact identities and
verdict vocabulary. EVR-01D binds those exact objects. An EVR-01E transparency
log may publish certificate digests and lifecycle events but MUST preserve
certificate bytes and MUST NOT turn publication into acceptance.
