# EVR-01C — Review Artifact Schemas

Contains eleven typed review artifact schemas, a complete example suite, hostile fixtures, and a semantic validator.

## Validate the complete suite

```bash
python tools/validate_evr_artifacts.py schemas --suite examples
```

## Validate one artifact

```bash
python tools/validate_evr_artifacts.py schemas examples/verdict.json
```

Requires Python 3 and `jsonschema`.
