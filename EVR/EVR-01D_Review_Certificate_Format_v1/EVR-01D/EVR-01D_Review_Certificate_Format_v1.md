# EVR-01D
# EverArcade Review Certificate Format
## Version 1.0 Candidate

**Status:** Candidate Standard  
**Category:** Normative  
**Identifier:** EVR-01D  
**Parent Standard:** EVR-01  
**Companion Standards:** EVR-01A, EVR-01B, EVR-01C  
**Version:** `1.0.0-candidate.1`

---

# 1. Purpose

EVR-01D defines the canonical signed certificate that summarizes and binds the result of an EverArcade Independent Verification Ceremony.

The certificate is the portable verification object consumed by:

- release systems;
- EverArcade Authority;
- World Factory;
- Registry;
- Platform services;
- transparency logs;
- XRPL or Xahau anchoring systems;
- offline verification tools;
- external reviewers.

The certificate does not replace the ceremony, package, evidence, reports, or review artifacts.

It cryptographically binds them.

---

# 2. Certificate Role

An EVR-01D certificate asserts that:

> A specific candidate, carried in a specific verification package, was reviewed under a specific EVR methodology by an identified reviewer, producing a specific verdict supported by identified review artifacts and evidence.

A certificate SHALL NOT claim more than the underlying review establishes.

---

# 3. Canonical Certificate Type

Every certificate SHALL declare:

```json
{
  "certificate_type": "everarcade.evr.review-certificate",
  "schema_version": "1.0.0-candidate.1"
}
```

The canonical media type is:

```text
application/vnd.everarcade.evr-review-certificate+json;version=1
```

---

# 4. Required Certificate Bindings

A certificate SHALL bind:

- certificate identity;
- review identity;
- candidate identity;
- package identity;
- EVR methodology;
- reviewer identity;
- verdict;
- review artifact set;
- human-readable reports;
- issuance time;
- validity state;
- signature policy;
- anchoring state;
- lineage.

---

# 5. Certificate Identity

Each certificate SHALL have a stable logical identifier.

Recommended format:

```text
EVRCERT-<YEAR>-<SEQUENCE>
```

Example:

```text
EVRCERT-2026-000001
```

The certificate SHALL also carry a content digest over the canonical unsigned certificate payload.

The content digest is the certificate's cryptographic identity.

---

# 6. Unsigned Certificate Payload

The unsigned payload consists of all certificate fields except:

- `signatures`;
- external transport metadata;
- local verification annotations.

The payload digest SHALL be computed before signatures are attached.

The payload digest SHALL NOT be copied from submitter input without independent recomputation.

---

# 7. Candidate Binding

The candidate binding SHALL include:

- candidate identifier;
- project;
- version;
- repository identity where applicable;
- one or more immutable content identities.

A branch name or mutable release tag SHALL NOT serve as the sole identity.

Permitted identity algorithms are:

- `sha256`
- `git-commit`
- `git-tree`
- `evr-sha256`

---

# 8. Verification Package Binding

The package binding SHALL include:

- package identifier;
- package class;
- package version;
- EVR-01B layout version;
- package manifest digest;
- package digest;
- checksum manifest digest;
- archive digest when archived.

The certificate package binding SHALL match the package reviewed.

---

# 9. Methodology Binding

The methodology object SHALL identify:

- EVR-01 version;
- EVR-01A version;
- EVR-01B version;
- EVR-01C version;
- applied extension standards.

A certificate SHALL NOT claim conformance to a methodology version not actually used by the review.

---

# 10. Reviewer Binding

The reviewer object SHALL identify:

- reviewer name;
- reviewer type;
- stable identifier where available;
- jurisdiction where relevant;
- reviewer key identifier;
- independence declaration;
- disclosed conflicts.

A certificate SHALL NOT convert a submitter self-review into an independent review by terminology alone.

---

# 11. Verdict Binding

The verdict binding SHALL include:

- verdict class;
- issued time;
- summary;
- verdict artifact identity;
- evidence artifact identities;
- finding artifact identities;
- condition artifact identities;
- residual artifact identities.

Canonical verdict classes are:

- `PASS`
- `PASS_WITH_DEBT`
- `PASS_WITH_CONDITIONS`
- `FAIL`
- `BLOCKED`

A `PASS_WITH_CONDITIONS` certificate SHALL reference at least one condition artifact.

A `PASS_WITH_DEBT` certificate SHALL reference at least one residual artifact.

A `PASS` certificate SHALL NOT bind an open blocking condition.

---

# 12. Review Artifact Root

A certificate SHALL bind the EVR-01C artifact set.

Version 1 uses an ordered artifact manifest and an artifact-set root.

The artifact manifest SHALL contain one entry per certified review artifact.

Each entry SHALL include:

- artifact identifier;
- artifact type;
- digest;
- package-relative path.

Entries SHALL be sorted by `artifact_id` using bytewise ascending UTF-8 order before root construction.

The artifact-set root SHALL be derived from the canonical serialized artifact manifest.

Future versions MAY define Merkle structures while preserving the Version 1 manifest-root profile.

---

# 13. Reports Binding

The certificate SHALL bind the required human-readable reports:

- Ceremony Report;
- Verification Report;
- Independent Evidence Report;
- Release Record;
- Verdict Report.

Each report binding SHALL include a digest and path.

---

# 14. Signature Policy

Every published EVR-01D certificate SHALL be signed.

At least one reviewer signature SHALL be present.

A release-authority signature MAY also be present.

Signature roles are:

- `REVIEWER`
- `RELEASE_AUTHORITY`
- `ACCEPTANCE_AUTHORITY`
- `TRANSPARENCY_LOG`
- `OTHER`

Every signature SHALL bind the certificate payload digest.

A signature SHALL include:

- role;
- signer identity;
- key identifier;
- algorithm;
- signed payload digest;
- signature representation;
- signing time.

---

# 15. Signature Algorithms

Version 1 permits:

- `minisign-ed25519`
- `ed25519`
- `jws-ed25519`
- `other`

Use of `other` SHALL include an extension specifying the verification profile.

Algorithm support does not imply trust in a signer.

Trust policy is external to the certificate format.

---

# 16. Validity State

Certificate status SHALL be one of:

- `ACTIVE`
- `SUPERSEDED`
- `REVOKED`
- `EXPIRED`
- `SUSPENDED`

A newly issued certificate SHOULD be `ACTIVE`.

Status changes SHALL be represented by a successor status record or certificate lineage event.

Historical certificate bytes SHALL remain immutable.

---

# 17. Expiration

Certificates MAY include `not_before` and `not_after`.

Absence of `not_after` means the certificate does not expire automatically.

Non-expiring certificates may still be superseded, revoked, or invalidated by discovery of compromised signing keys or material review defects.

---

# 18. Acceptance Separation

Technical verification and organizational acceptance remain separate.

The certificate SHALL include an acceptance state:

- `NOT_EVALUATED`
- `PENDING`
- `ACCEPTED`
- `ACCEPTED_WITH_CONDITIONS`
- `REJECTED`

A `PASS` verdict SHALL NOT imply `ACCEPTED`.

---

# 19. Anchoring

Certificates MAY be anchored externally.

Anchor types include:

- `XRPL`
- `XAHAU`
- `TRANSPARENCY_LOG`
- `GIT`
- `OTHER`

An anchor record SHALL identify:

- anchor type;
- network or system;
- transaction or entry identifier;
- anchored digest;
- observed time;
- confirmation state.

Anchoring proves publication or timestamp evidence according to the anchor system.

It does not prove technical correctness.

---

# 20. Lineage

A certificate MAY identify:

- predecessor certificate;
- successor certificate;
- superseded certificate;
- related review certificates;
- revocation record;
- correction reason.

Certificates SHALL NOT overwrite predecessor history.

---

# 21. Canonicalization

The unsigned payload SHOULD be serialized using the EverArcade canonical JSON profile when available.

Until a dedicated EVR canonicalization profile is adopted, implementations SHALL:

- encode as UTF-8;
- reject duplicate keys;
- use deterministic object-key ordering;
- use deterministic array ordering where this standard defines ordering;
- preserve exact string values;
- avoid insignificant numeric representation differences;
- compute the digest from the exact serialized payload bytes.

The canonicalization profile used SHALL be declared in `payload.canonicalization`.

---

# 22. Certificate Validation

Validation SHALL include:

1. duplicate-key rejection;
2. JSON Schema validation;
3. payload digest recomputation;
4. certificate identity validation;
5. candidate and package identity consistency;
6. artifact manifest ordering;
7. artifact-set root recomputation;
8. artifact digest recomputation;
9. verdict semantic validation;
10. reviewer independence declaration validation;
11. signature validation;
12. signature-role policy validation;
13. validity-state evaluation;
14. time-window evaluation;
15. anchor consistency where anchors are present;
16. lineage consistency.

Schema validation alone is insufficient.

---

# 23. Revocation

A certificate SHALL be revoked when:

- the reviewer signing key was compromised before signing;
- the certificate payload was materially false;
- the certificate binds the wrong candidate or package;
- the review was not independent where independence was claimed;
- the artifact root does not represent the reviewed artifacts;
- the signature is invalid.

Revocation SHALL preserve the original certificate and issue a separate revocation record or successor certificate.

---

# 24. Security Requirements

Consumers SHALL:

- verify signatures against trusted out-of-band keys;
- recompute all digests;
- reject untrusted bundled keys as sole trust roots;
- reject duplicate artifact identifiers;
- reject duplicate manifest paths;
- reject path traversal;
- reject certificate and artifact identity mismatches;
- treat anchors as publication evidence only;
- preserve original certificate bytes;
- avoid trusting status fields without authenticated status records.

---

# 25. Minimum Conformance

An EVR-01D certificate conforms only when:

- it validates against the canonical schema;
- the unsigned payload digest recomputes;
- the artifact manifest is complete and ordered;
- the artifact-set root recomputes;
- all bound artifact digests recompute;
- verdict semantic rules pass;
- at least one reviewer signature verifies;
- certificate validity rules pass;
- candidate, package, review, and artifact identities agree.

---

# 26. Relationship to Other EVR Standards

```text
EVR-01
Ceremony
   │
   ├── EVR-01A
   │   Aggregate verification record
   │
   ├── EVR-01B
   │   Verification package
   │
   ├── EVR-01C
   │   Typed review artifacts
   │
   └── EVR-01D
       Signed review certificate
```

EVR-01D is the portable trust object.

Its trust remains grounded in reproducible evidence.

---

# 27. Guiding Principle

A certificate is not a substitute for verification.

It is a cryptographic pointer to verification that already occurred.

The certificate is trustworthy only because independent parties can resolve its bindings, reproduce its evidence, and verify its signatures.
