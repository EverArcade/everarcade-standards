# EVR-01D Review Certificate Format

Lifecycle: **Release Candidate**
Version: `1.0.0-rc.1`
Dependencies: EVR-01, EVR-01A, EVR-01B, EVR-01C

EVR-01D defines a portable signed result for an independent EVR review. A
certificate records technical evidence; it is not an acceptance decision.

Run the complete suite:

```bash
python3 tools/generate_suite.py
python3 tools/run_conformance.py
python3 -m pytest -q
python3 tools/validate_certificate.py fixtures/valid/pass.json
sha256sum -c SHA256SUMS
```

The test key registry contains deliberately public, non-production Ed25519
seeds. It exists only to make examples and replay deterministic.
Reference dependencies are version-bound in `requirements.txt`.

Start with [the normative specification](EVR-01D_Review_Certificate_Format_v1.md)
and [the conformance statement](conformance/CONFORMANCE.md).
