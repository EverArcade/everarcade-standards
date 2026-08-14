# EVR-01DR Final Verification Report

This report is regenerated conceptually from the commands below; numeric
conformance totals are authoritative only in the runner output.

```bash
python3 tools/generate_suite.py
python3 tools/run_conformance.py
python3 tools/validate_certificate.py fixtures/valid/pass.json
python3 -m pytest -q
sha256sum -c SHA256SUMS
```

Executed result on 2026-07-26:

- 14 schemas passed Draft 2020-12 metaschema and local-reference validation.
- The runner discovered and executed 15 valid and 53 hostile fixtures.
- Unexpected valid failures: 0.
- Unexpected hostile passes: 0.
- Pytest: 18 passed.
- Deterministic issuance replay: byte-identical.
- EVR-01A example, EVR-01B manifest, and 12-object EVR-01C suite regressions:
  PASS.
- Package checksum verification: PASS.
- Result: PASS.

No production key or acceptance decision is part of this package.
