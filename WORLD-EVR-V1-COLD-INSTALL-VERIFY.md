# world.evr v1 cold-install verification

The historical frozen tag object `c70e02f0b30438414cbefc62dd15083006072a54` was unavailable and was not recreated. Governance V2 Sequence 41 authorizes the distinct immutable replacement reference below.

```bash
git clone --no-checkout https://github.com/lj26ft/everarcade-graph-runtime.git world-evr-v1
cd world-evr-v1
git fetch origin refs/tags/world-evr-v1-candidate-50f465fd-publication-binding-v1
git checkout --detach FETCH_HEAD
test "$(git rev-parse HEAD)" = b20a2446e12d32a26987c33c3fa14c0caf822b75
test "$(git rev-parse HEAD^{tree})" = 0b0621ecbb4af3a9afb3b964a024faec9892e0ce
cargo build --release --locked
cargo test --release -p graph-runtime --test world_transition_verifier_v3 verified_evidence_drives_transition_and_raw_caller_state_cannot
```

Retrieve governed metadata and evidence independently from `https://github.com/lj26ft/everarcade-standards.git`, branch `governance/governance-authority-registry-01a1`. Verify `PUBLICATION-SHA256SUMS`, the public keys under `governance/keys`, and the final evidence directory named in `WORLD-EVR-V1-CURRENT-PRODUCTION-RELEASE.json` before relying on the release.

No originating-workspace path or private signing key is required.
