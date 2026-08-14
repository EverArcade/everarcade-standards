# Canonical world.evr v1 Authority Contract

Status: base contract Accepted 1.0.0 by `WORLD-EVR-V1-CONTRACT-01A1`;
active runtime-profile successor adopted by `WORLD-EVR-V1-CONTRACT-01A3`.

The historical A1 package remains independently resolvable through
`decision.json`, `decision.json.minisig`, and `adoption-record.json`. The active
runtime-profile resolution is machine-readable in `active-runtime-profile.json`.
It selects Adapter 02, Binding V2, and exact frozen Graph Runtime RC1 for new
V2-bound packages without silently reinterpreting A1 packages.

Verification:

```sh
minisign -V \
  -p ../../../governance/keys/founding-authority-3BCA5F011596A147.pub \
  -m decision.json \
  -x decision.json.minisig
```

Verify the active A3 successor with the same public key against
`adoptions/WORLD-EVR-V1-CONTRACT-01A3/decision.json` and its adjacent
`.minisig` file.
