# EVR-DT Conformance Package — candidate 0.1

This package is a draft and **not** a certification, adoption, R3 qualification, or proof of real-world interoperability.

## Contents
- JSON Schema Draft 2020-12 twin envelope and artifact reference contracts.
- Positive and negative synthetic fixtures with expected outcomes.
- Offline Python test harness (requires separately installed jsonschema; no installation performed).
- Deterministic SHA-256 artifact reference resolution confined to a fixture root.
- Crosswalk and integration contract for EVR-01A/01B/01C/01D; real-schema adapter remains OPEN.

## Run (only in an independently authorized environment)
`python -m pip install jsonschema` (installation requires its own authorization)
`python -m unittest discover -s EVR/EVR-DT/conformance/tests -v`

No test has been executed by this GitHub connector. All execution status is **NOT_RUN**. No external network, wallet, payments, Xaman, production world, or R3 artifacts are used.

## Claim ladder
SCHEMA_VALID does not mean LIVE, REPLAYED, independently verified or CERTIFIED. Any production or interoperability claim requires evidence from actual integrations.
