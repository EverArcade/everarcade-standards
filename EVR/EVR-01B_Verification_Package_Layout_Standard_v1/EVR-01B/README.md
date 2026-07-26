# EVR-01B — Verification Package Layout Standard

This package contains the normative EVR-01B standard and its machine-readable implementation assets.

## Contents

- `EVR-01B_Verification_Package_Layout_Standard_v1.md`
- `schema/evr-package-manifest.v1.schema.json`
- `examples/evr-package-manifest.signed.json`
- `examples/minimal-package/`
- `fixtures/invalid/offline-policy-network-entry.json`
- `tools/validate_evr_package.py`

## Validate a manifest

```bash
python tools/validate_evr_package.py   schema/evr-package-manifest.v1.schema.json   examples/evr-package-manifest.signed.json
```

## Validate a manifest and package layout

```bash
python tools/validate_evr_package.py   schema/evr-package-manifest.v1.schema.json   examples/minimal-package/PACKAGE-MANIFEST.json   examples/minimal-package
```

The reference validator requires Python 3 and `jsonschema`.

```bash
python -m pip install jsonschema
```
