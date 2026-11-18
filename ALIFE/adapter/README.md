# ALIFE → EVR-01C executable adapter (candidate)

Install `python -m pip install jsonschema>=4.18`. Run `python -m unittest discover -s ALIFE/adapter -p 'test_*.py'` from repository root. Invoke `python ALIFE/adapter/adapter.py record.json package_dir`.

The adapter validates against the **actual repository ALIFE draft schema and EVR-01C candidate evidence schema**, rejects duplicate JSON keys, checks package-relative references, recomputes SHA-256 on actual bytes, checks byte lengths and candidate binding, and emits only `SUBMITTER` evidence. Record `evidence_refs` entries use provisional `path|sha256:<64hex>|size` strings pending a typed ALIFE schema revision. Do not include untrusted separators in paths.

**Limits:** This is a single EVR-01C evidence artifact, not an EVR-01A aggregate record or complete EVR-01C review suite. It does not verify signatures, reviewer independence, canonical world.evr replay, scientific validity, or EVR package acceptance. Integration tests are repository-schema tests; actual runtime replay integration is still pending. Inputs must be trusted local files within a controlled package directory; symbolic-link escape is rejected after resolution. This is an experimental adapter, not a production security boundary.
