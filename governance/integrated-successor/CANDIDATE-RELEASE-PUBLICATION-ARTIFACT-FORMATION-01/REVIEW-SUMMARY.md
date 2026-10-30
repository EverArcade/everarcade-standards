# Candidate 2 release-publication artifact formation

FAIL. The first exact formation check found a circular deciding dependency: the active release-manifest schema requires `publication_tuple_id`, while the active publication-tuple contract requires `release_manifest_sha256`.

The prior protocol dry run omitted the required tuple field when hashing its manifest core, so that result is non-voting for actual formation. No release tag, package, manifest, attestation, promotion, or production-currentness mutation was created.

Required recovery boundary: `WORLD-EVR-V1-PRODUCTION-GOVERNANCE-INTEGRATED-SUCCESSOR-CANONICAL-RELEASE-PUBLICATION-PROTOCOL-CIRCULAR-IDENTITY-DEPENDENCY-CLOSURE-01`.
