# Canonical world.evr v1 Authority Contract

Status: Accepted 1.0.0 by `WORLD-EVR-V1-CONTRACT-01A1`.

This package adopts the canonical compiler, distributable `world.evr/1.0` archive, `everarcade.world-graph-adapter.v1`, `everarcade.world-graph-binding.v1`, and exact qualified Graph Runtime binding. The signed decision and subject fingerprint are public verification inputs.

Verification:

```sh
minisign -V \
  -p ../../../governance/keys/founding-authority-3BCA5F011596A147.pub \
  -m decision.json \
  -x decision.json.minisig
```
