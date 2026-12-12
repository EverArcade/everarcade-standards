# Interoperability corpus fixture baseline

Run from the repository root with Python 3.10 or newer:

```sh
python3 -B interop/conformance/corpus/verify.py
```

The verifier checks all 40 pinned source documents and reruns the earlier core,
replay and pilot batches. It reports which executable cases or pilot slices
cover each module. Expected outcomes are fixed in the tests. The captured
Qwen plan hashes record the proposal inputs.

These checks exercise synthetic semantic references. Per-module evidence
requests are preserved in sources.json so contributors can compare the current
coverage against the full requirements. A passing baseline leaves actual
runtime/provider bindings, cryptographic transcript and signature verification,
ledger finality, privacy verification and independent implementations open
where the corresponding candidate calls for them. Local labels, exact units,
ordering and policy choices in the fixtures apply only to those fixtures.

See [candidate acceptance evidence](ACCEPTANCE.md) for the remaining work.
