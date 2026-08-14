# EverArcade Standards Governance

The effective founding constitution is in `constitution/`. The canonical machine-readable authority registry is `registry/authorities.json`; namespace matching is exact and defined by `registry/namespaces.json`.

Public verification:

```sh
minisign -V \
  -p governance/keys/founding-authority-3BCA5F011596A147.pub \
  -m governance/constitution/founding-payload.json \
  -x governance/constitution/founding-payload.json.minisig
```

Ordinary standards adoption requires an active, scope-matching Accepting Authority. Constitutional and authority-lifecycle changes require the active Governance Root. Genesis authority terminated when this package became effective.
