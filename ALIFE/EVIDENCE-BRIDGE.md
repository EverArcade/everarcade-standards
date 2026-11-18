# ALIFE → EVR-01A / EVR-01C evidence bridge (draft)

This is a **mapping contract**, not a complete EVR record, review, or certificate. The ALIFE checker is submitter-side evidence only.

| ALIFE source | EVR destination | Requirement |
|---|---|---|
| artifact_digest, model_digest | EVR-01A candidate / EVR-01C candidate_id | Bind exact immutable candidate with approved identity policy |
| profile, schema_version | EVR-01A scope; EVR-01C extensions | Namespaced ALIFE metadata must not redefine EVR fields |
| evidence_refs | EVR-01A evidence / EVR-01C evidence artifacts | Resolve typed, digest-checked, candidate-bound references |
| verification_status | EVR-01A verification stages | Local fixture checks are SUBMITTER evidence, not reviewer PASS |
| scientific_validation_status | EVR-01A scope, residuals, conditions | Never infer scientific validity from EVR technical verdict |
| domain and events | EVR-01C evidence attachment | Preserve provenance; redact sensitive payloads |

EVR-01A candidate v1 requires record_type everarcade.evr-verification-record, schema_version 1.0.0-candidate.1, review_id, ceremony, candidate, package, reviewer, scope, verification, evidence, findings, residuals, conditions, verdict, acceptance, reports, lineage and created_at. EVR-01C candidate v1 requires artifact_type, schema_version, artifact_id, review_id, candidate_id, created_at and producer. Neither can be synthesized truthfully from fixture results alone. Its references, signatures, digests and reviewer independence must be checked separately.

No R3 scope changes or independent certification claims are authorized.
