# ALIFE Scientific Evidence Integration Gate — engineering handoff

**Status:** Draft, not production qualified. **Priority:** R3 independent re-test remains first.

## Delivered in this proposal branch
- Eight candidate ALIFE standards and crosswalk to Vivarium / biological twins.
- Machine-readable synthetic domain fixtures with positive and negative expectations.
- Python semantic fixture checker.
- Schema-backed submitter evidence adapter that reads the existing EVR-01C evidence schema.
- Digest and byte-length checks for local evidence references, candidate binding, path containment, and duplicate JSON key rejection.
- Eight adapter test cases and GitHub Actions workflow.

## Required gates before integration claims
| Gate | Evidence required | Current status |
|---|---|---|
| A: CI | GitHub Actions green run with immutable commit SHA and logs | NOT VERIFIED |
| B: JSON Schema | Validate fixture inputs against draft ALIFE schema; adapter output against actual EVR-01C schema | Code written, run unverified |
| C: EVR completeness | Full EVR-01A record and EVR-01C suite, cross-artifact references, signed artifacts where applicable | NOT IMPLEMENTED |
| D: Evidence integrity | Reject symlink escapes, path traversal, missing files, altered bytes, bad digests and duplicate references | Code written, run unverified |
| E: Vivarium | Ingest an actual experiment with model/version, state history, agent lineage, controls, and replay evidence | NOT IMPLEMENTED |
| F: world.evr | Compare independently recomputed state roots or declare recorded-trace-only verification | NOT IMPLEMENTED |
| G: Scientific validation | Held-out outcomes, uncertainty calibration, limitations and independent domain review | NOT IMPLEMENTED |
| H: Security/privacy | Threat model, data minimization, private evidence handling, fuzzing and external review | NOT IMPLEMENTED |

## Next integration artifact contract

A Vivarium or world.evr exporter should produce a controlled package directory containing:
- `experiment.json`: hypothesis, controls, declared profile, input ordering and outcome metrics
- `model.json`: model identity, pinned dependencies and execution semantics
- `events.jsonl`: ordered committed inputs and receipts, with explicit timestamp model
- `state-roots.json`: initial/final/checkpoint state roots, if supported by verified runtime
- `replay-report.json`: executor identity, environment, command, independently computed comparison and failure details
- `alife-evidence.json`: typed ALIFE record with actual content hashes and package-relative references

No exporter may mark scientific validity or independent review PASS by default. Actual replay integration must not use synthetic digests or test fixtures as if they were production evidence.

## Known design debt
1. The draft ALIFE evidence schema uses string references; replace with typed structured references after compatibility review.
2. The current adapter checks individual file hashes but does not establish package manifest/DAG completeness, cryptographic signatures, EVR-01A aggregate conformance, or canonical world.evr state-root replay.
3. The fixture checker is a semantic smoke checker, not a general JSON Schema validator.
4. Some schema fields are illustrative and lack domain-reviewed units, time and numeric determinism contracts.
5. CI workflow uses version tags for third-party actions and a pip dependency range; pin immutable actions and a dependency lock for qualification.
6. All human or clinical data must remain outside this experimental pipeline until privacy and domain governance are accepted.

## Ownership / nonblocking authorization
Documentation, isolated fixtures, schema tests and controlled local tooling can advance in this branch. No modifications to the R3 frozen candidate, authority keys, privileged host commands, or independent review scope. Merge and standard adoption require explicit Standards Owner governance.
