# EVR-01A — Verification Record Schema

**Status:** Candidate Standard  
**Version:** 1.0.0-candidate.1  
**Parent:** EVR-01 — EverArcade Independent Verification Ceremony

EVR-01A defines the canonical machine-readable verification record for EVR-01 ceremonies.

## Contents

- `EVR-01A_Verification_Record_Schema_v1.md` — normative specification
- `schema/evr-verification-record.v1.schema.json` — JSON Schema Draft 2020-12
- `examples/evr-record.pass.json` — complete valid record
- `examples/evr-record.pass-with-conditions.json` — conditional verdict example
- `fixtures/invalid/missing-candidate-digest.json` — invalid fixture
- `tools/validate_evr_record.py` — schema and semantic validator

## Validation

```bash
python -m pip install jsonschema
python tools/validate_evr_record.py schema/evr-verification-record.v1.schema.json examples/evr-record.pass.json
```

Canonical media type:

```text
application/vnd.everarcade.evr-verification-record+json;version=1
```
