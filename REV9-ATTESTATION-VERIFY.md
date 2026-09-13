# world.evr v1 rev9 attestation verification

From the documented standards publication branch `publication/world-evr-v1-candidate-50f465fd`, run `sha256sum -c PUBLICATION-SHA256SUMS`, then `sha256sum -c REV9-ATTESTATION-PUBLICATION-SHA256SUMS`, then `python3 REV9-ATTESTATION-VERIFY.py`. The last command requires Python 3, `jsonschema`, and `minisign`; it reads only this checkout. It verifies the exact signed rev9 object, Sequence 46 schema pointer, corrected attestation predecessor pointer, candidate record, qualification seal, authority registration and signatures, release-content commitment, and unchanged 50f production currentness.

The rev9 attestation is available for qualified candidate 38b. It does not promote 38b, supersede 50f, or solve candidate-source acquisition.
