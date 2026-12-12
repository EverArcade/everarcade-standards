# Command, replay and scenario semantic fixtures

Run from the repository root with Python 3.10 or newer:

```sh
python3 -B interop/conformance/replay/verify.py
```

The fixed cases check a single-world journal, replay commitment and history
coverage, witness subject and freshness, and scenario ruleset and schema pins.
The verifier checks the source hashes and records the proposal hashes.

Fixture controller labels, journal positions, SHA-256 commitments and witness
ages are synthetic policy choices. Runtime receipt encoding, authenticated
adapters, witness signatures and independent replay remain open. Scenario pins
are compared as identifiers. Independent loaders and actual schema validation
remain open. Authority signing transcripts and historical rotation are outside
this batch pending a concrete authority binding.
