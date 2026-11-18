# EVR verification integration — adapter boundary

Status: OPEN pending inspection of canonical EVR-01A and EVR-01B schema definitions and independent integration tests.

1. An EVR-DT observation references a canonical, content-addressed artifact and declares observation/source time, source identity and authority.
2. Adapter resolves the referenced artifact from an explicit root and verifies byte-level SHA-256 before any parsing.
3. Adapter emits a **candidate** mapping to EVR-01A verification record fields, preserving source digest, canonicalization method, claim level and NOT_RUN limitations.
4. Adapter adds referenced artifacts to the EVR-01B package manifest using the manifest's actual schema, not invented fields.
5. EVR-01C review records and EVR-01D certificates may be linked only when independently produced; they cannot be synthesized.
6. Negative tests must reject absent or altered artifacts, unsupported versions, unauthorized claims and duplicate conflicting IDs.
7. Replay consumes recorded external observations, never reissues payments or physical commands.

**Do not claim EVR-schema compatibility until actual EVR schema files are inspected and schema-valid integration tests pass.**
