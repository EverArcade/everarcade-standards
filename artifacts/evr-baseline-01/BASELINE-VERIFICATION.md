# Baseline Verification

Result: **PASS WITH DEBT — ADOPTABLE**

## Passing checks

- 36 JSON files parsed;
- no YAML files were present;
- 14 Draft 2020-12 schemas passed meta-schema checks;
- 160 schema references resolved locally or by exact in-tree `$id`;
- 14 schema IDs were unique;
- four Python tools compiled with bytecode redirected outside the repository;
- Markdown contained no relative links requiring resolution;
- EVR-01A: two valid examples accepted and one hostile rejected;
- EVR-01B: signed manifest accepted and offline-policy hostile rejected;
- EVR-01C: 11-artifact suite accepted and hostile rejected;
- EVR-01D: two examples accepted structurally and its hostile rejected.

## Preserved validation debt

1. EVR-01B's minimal package declares required `reviewer-evidence/` and
   `reports/` directories but those directories are absent, so layout
   validation fails.
2. EVR-01B's example `SHA256SUMS` is illustrative rather than a valid checksum
   manifest.
3. EVR-01D examples contain illustrative payload and artifact-root digests.
   Structural mode passes; strict recomputation correctly rejects both.
4. EVR-01D prose contains abbreviated hashes and signature placeholders.
5. Existing tools return usage status 2 rather than implementing `--help`.
6. No automated test framework or repository-wide conformance runner exists.
7. No repository license is established.

These are ordinary Candidate-standard defects appropriate for successor work,
not repository-integrity blockers. They are preserved byte-for-byte so future
remediation is visible as a diff.

