# RC-02.13 production-current pointer formation

FAIL at the first post-formation downstream readiness defect. The RC-02.13 pointer was already atomically formed, signed, published, and independently verified before the defect was reached. Its pointer digest is `sha256:156b4d1d197f7612ac374c95d01323f19fcdf2d08dc246663d0507464fa8ecd2`; the derived current-head/CAS digest is `sha256:eb2a6aa3fd622a4260560245be707e93799ced4eb5c2699823225a493d82334a`.

The activated release-attestation schema declares v3.4 but its strict `release_attestation_schema_id` property still has the stale v3.3 constant. Candidate 2 attestation readiness therefore fails closed. No attestation or production transition occurred. Recovery requires a Sequence-29 strict cross-schema self-identity/currentness closure; this formation task does not patch it.
