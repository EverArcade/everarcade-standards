# EVR-01D — Review Certificate Format

EVR-01D defines the signed, portable certificate representing the result of an EVR-01 independent verification ceremony.

## Package contents

- `EVR-01D_Review_Certificate_Format_v1.md`
- `schema/evr-review-certificate.v1.schema.json`
- `examples/review-certificate.pass-with-conditions.json`
- `examples/review-certificate.anchored.json`
- `fixtures/invalid/pass-with-conditions-without-condition.json`
- `tools/validate_evr_certificate.py`

## Structural and semantic validation

```bash
python tools/validate_evr_certificate.py   schema/evr-review-certificate.v1.schema.json   examples/review-certificate.pass-with-conditions.json
```

## Strict digest validation

```bash
python tools/validate_evr_certificate.py   schema/evr-review-certificate.v1.schema.json   certificate.json   --strict-digests
```

The examples use illustrative digest values and are intended for structural validation. Production certificate builders must compute the payload digest and artifact-set root from the exact canonical bytes.

The validator requires Python 3 and `jsonschema`.

```bash
python -m pip install jsonschema
```
