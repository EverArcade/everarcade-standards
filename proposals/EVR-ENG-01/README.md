# EVR-ENG-01 machine-checkable candidate package

Status: candidate; not ratified. No actual world.evr runtime conformance is claimed.

## Contents
- `schema/conformance.schema.json`: JSON Schema Draft 2020-12 for the evidence record.
- `tools/check.py`: offline, read-only structural/semantic checker with SHA-256 artifact verification.
- `tools/test_checker.py`: synthetic positive and negative self-tests.
- `fixtures/synthetic-positive.json`: deliberately synthetic record; never use as certification evidence.

## Run
From `proposals/EVR-ENG-01`:

```sh
python -m pip install jsonschema
python tools/test_checker.py
python tools/check.py fixtures/synthetic-positive.json
```

For real artifact digests use `--artifact-root PATH`. To validate a linked EVR-01A verification record against the actual existing schema, supply `--evr01a-schema ../../EVR/EVR-01A/schema/evr-verification-record.v1.schema.json`. The checker validates the referenced record against the existing schema; it does not assert the ceremony occurred, verify signatures, or independently execute replay.

## Limits and next integration
F01–F10 are **evidence slots**, not executors. These tests verify that required fixture identifiers and declared evidence are present, not that the claimed underlying behavior occurred. F06 is mandatory when `cross_platform_claim=true`; F10 when `performance_claim=true`. An independent reviewer must inspect and reproduce underlying results. A future adapter must run real world.evr / Vivarium / World Factory binaries in an explicitly authorized sandbox and emit content-addressed evidence tied to their actual schema versions.

Do not use synthetic fixtures to claim a product PASS. R3 is nonblocking and the frozen successor must remain untouched. No credential, network, deployment, production, or security-gate execution is authorized by this package.
