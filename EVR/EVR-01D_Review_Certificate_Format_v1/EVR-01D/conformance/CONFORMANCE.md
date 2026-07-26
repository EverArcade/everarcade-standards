# EVR-01D Conformance

`fixture-index.json` is the exhaustive fixture declaration. The runner discovers
files independently, rejects inventory mismatches, invokes
`tools/validate_certificate.py` as a subprocess for every fixture, and computes
all totals from execution records.

```bash
python3 tools/run_conformance.py
```

Passing requires:

- every declared fixture is discovered;
- every discovered fixture is executed;
- every valid fixture returns its declared lifecycle result;
- every hostile returns its single primary failure code;
- zero unexpected valid failures;
- zero unexpected hostile passes.

The test suite separately exercises schema metaschema checking, local reference
resolution, all signature roles, cycle detection, CLI exit behavior, the
`INTERNAL_ERROR` boundary, and byte-identical deterministic issuance.
