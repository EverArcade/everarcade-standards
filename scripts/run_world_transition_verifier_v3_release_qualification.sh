#!/usr/bin/env bash
set -euo pipefail

# This is a qualification-only harness. The explicit feature enables the narrow
# isolated fixture in an optimized integration-test binary; production builds
# remain feature-free and retain the rejecting stub.
release_root=${1:?usage: run_world_transition_verifier_v3_release_qualification.sh RELEASE_ROOT}
cd "$release_root"
exec cargo test --release -p graph-runtime --features test-authority \
  --test world_transition_verifier_v3 \
  verified_evidence_drives_transition_and_raw_caller_state_cannot
