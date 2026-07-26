# EVR-01
# EverArcade Independent Verification Ceremony
## Version 1.0 Candidate
### Chapter 6 — Authenticity and Signing Ceremony

**Status:** Candidate Standard

**Category:** Normative

**Identifier:** EVR-01-06

---

# 1. Purpose

This chapter defines the EverArcade Authenticity and Signing Ceremony.

The purpose of the ceremony is to establish the cryptographic authenticity of a frozen Verification Package before it is distributed for independent verification.

Authenticity answers one question:

> **"Did this package originate from the claimed Release Authority without modification?"**

Authenticity does **not** answer whether the package is technically correct.

Technical correctness is established only through independent verification.

---

# 2. Scope

This chapter governs:

- package signing
- signing authorities
- signature verification
- public key publication
- signing records
- authenticity failures
- trust boundaries

This chapter does not define a specific cryptographic algorithm.

Projects MAY adopt different signing technologies provided they satisfy the requirements of EVR-01.

---

# 3. Authenticity Principles

Every authenticity ceremony SHALL satisfy the following principles.

## Principle 1

Identity SHALL exist before signing.

---

## Principle 2

Checksums SHALL exist before signing.

---

## Principle 3

Signing authenticates identity.

It does not validate correctness.

---

## Principle 4

Private signing keys SHALL never become part of the Verification Package.

---

## Principle 5

Every signature SHALL be independently verifiable.

---

## Principle 6

Failure to authenticate SHALL halt the verification ceremony.

---

# 4. Ceremony Sequence

The canonical authenticity sequence is:

```
Candidate Freeze

↓

Package Construction

↓

Checksum Generation

↓

Signing Ceremony

↓

Signature Verification

↓

Distribution

↓

Independent Verification
```

No later stage SHALL precede an earlier stage.

---

# 5. Signing Authority

Every signature SHALL identify a Signing Authority.

Examples include:

- EverArcade Release Authority
- Regional Release Authority
- Operator Release Authority
- Project Release Authority

The identity of the Signing Authority SHALL be documented.

---

# 6. Signing Keys

Signing Authorities SHALL maintain:

- private signing keys
- public verification keys
- key identifiers
- key continuity records

Private keys SHALL remain confidential.

Public keys SHALL be published.

---

# 7. Protected Material

The Signing Ceremony SHALL authenticate the Verification Package.

At minimum, the ceremony SHALL authenticate:

- checksum manifest
- package identity
- signing authority
- candidate identity

Projects MAY authenticate additional artifacts.

---

# 8. Checksum Manifest

The checksum manifest SHALL be finalized before signing.

The Signing Ceremony SHALL authenticate the checksum manifest rather than individual files whenever practical.

This allows independent verification of every protected artifact through a single authenticated manifest.

---

# 9. Detached Signatures

Detached signatures SHOULD be used.

Detached signatures preserve the immutability of protected artifacts.

Detached signatures SHALL be distributed with the Verification Package.

---

# 10. Signing Ceremony

The Signing Ceremony SHALL include:

1. verification of package completeness;
2. verification of checksum generation;
3. invocation of the signing tool;
4. secure access to the signing key;
5. creation of the detached signature;
6. verification of the resulting signature.

Each step SHALL be recorded.

---

# 11. Human Participation

Private key operations MAY require human participation.

Examples include:

- hardware security modules;
- password entry;
- smart cards;
- secure tokens;
- offline signing devices.

Human participation SHALL NOT weaken reproducibility.

---

# 12. Protection of Private Keys

Private signing keys SHALL:

- never be committed to source control;
- never be included in Verification Packages;
- never appear in logs;
- never appear in transcripts;
- never appear in generated documentation.

Verification Packages SHALL contain only public verification material.

---

# 13. Public Keys

Every Verification Package SHALL identify the public key required for signature verification.

Projects SHOULD publish public keys through multiple independent channels.

Examples include:

- repository
- website
- release documentation
- transparency logs
- independent operators

---

# 14. Key Continuity

Signing Authorities SHOULD preserve long-term key continuity.

When key rotation occurs, continuity documentation SHALL identify:

- retiring key;
- successor key;
- rotation date;
- reason for rotation.

Historical signatures SHALL remain verifiable.

---

# 15. Signature Verification

Before Independent Verification begins, the reviewer SHALL:

- obtain the published public key;
- verify the detached signature;
- verify authenticated checksums.

Verification SHALL occur independently of the submitter.

---

# 16. Authenticity Failures

Authenticity fails whenever:

- signature verification fails;
- incorrect public key is used;
- authenticated checksums fail;
- signed identity differs from candidate identity;
- signature is missing when required.

Authenticity failures SHALL terminate the ceremony.

---

# 17. Successful Authenticity

Successful authenticity establishes:

- package origin;
- package integrity;
- signing authority identity.

Successful authenticity SHALL NOT be interpreted as evidence of technical correctness.

---

# 18. Signing Record

Every Signing Ceremony SHOULD produce a Signing Record.

The Signing Record SHOULD include:

- signing authority;
- key identifier;
- signing timestamp;
- authenticated artifact;
- signing tool;
- signature status.

The Signing Record becomes part of package provenance.

---

# 19. Multiple Signatures

Projects MAY support multiple signatures.

Examples include:

- project authority;
- organizational authority;
- regional authority;
- archival authority.

Each signature SHALL identify its signer.

Independent verification SHALL specify which signatures are required.

---

# 20. Signature Algorithms

EVR-01 intentionally avoids mandating a single signature algorithm.

Conforming algorithms SHALL provide:

- strong cryptographic authenticity;
- public verification;
- deterministic verification procedures;
- documented security assumptions.

Project-specific standards MAY require particular algorithms.

---

# 21. Trust Boundary

Signing establishes a trust boundary between:

```
Package Preparation

↓

Authenticated Package

↓

Independent Reviewer
```

After signing, the package SHALL be treated as immutable.

Any modification SHALL invalidate authenticity.

---

# 22. Re-signing

Packages SHALL NOT be re-signed after modification.

Modified packages SHALL become successor candidates.

The successor candidate SHALL receive:

- new checksums;
- new signature;
- new identity.

---

# 23. Offline Verification

Authenticity SHOULD remain verifiable without contacting the Signing Authority.

Verification SHOULD require only:

- Verification Package;
- detached signature;
- published public key.

Offline verification improves long-term reproducibility.

---

# 24. Transparency

Projects SHOULD document:

- signing policy;
- key management policy;
- public key distribution;
- key rotation policy.

Transparency improves long-term confidence.

---

# 25. Conformance Requirements

An EVR-01 conforming Signing Ceremony SHALL:

- authenticate package identity;
- protect private signing keys;
- publish public verification keys;
- support independent signature verification;
- halt upon authenticity failure;
- preserve signing records;
- prohibit modification of authenticated packages.

---

# 26. Transition

Authenticity establishes **who produced the package**.

The next chapter establishes **how an Independent Reviewer evaluates that package**.

Only after authenticity has been established may the Independent Reviewer begin transforming claims into independently reproducible evidence.
