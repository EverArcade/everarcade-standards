# Pinned graph starter world

This starter assembles the exact packaged linear graph from the pinned world.evr
candidate. The lock records the immutable source commit and tree, Rust and Cargo
input pins, the package member hashes, and all 40 standards candidate revisions.
The starter declares three module dependencies. Package and static graph
validation are the exercised interfaces. The catalog records candidate specs
and dependency pins for extension.

## Independent builder handoff

An authorized second builder needs Git, Python 3, the locked Rust toolchain and
Cargo dependency cache, and read access to the runtime repository named in
`world.lock.json`. From the standards checkout root, run:

```sh
git clone --no-checkout https://github.com/lj26ft/everarcade-graph-runtime.git /tmp/starter-runtime
git -C /tmp/starter-runtime checkout --detach c1e1cce305e00586fdc303aa64fd11a4cb1f8801
# Prepare the pinned toolchain and dependency cache if needed.
(cd /tmp/starter-runtime && cargo +1.97.1 fetch --locked)
python3 -B interop/starter-world/build.py /tmp/starter-runtime /tmp/starter-result
cmp /tmp/starter-result/receipt.json interop/starter-world/expected-receipt.json
```

Use fresh paths. Return the receipt, the runtime and standards commit, build
environment, and any acquisition or verification errors. A matching receipt
demonstrates matching fixture bytes and static verification.

Anonymous acquisition is blocked by the private runtime source. The runtime
rejected a clean local execution attempt with "operator authority unavailable."
Execution and replay require the candidate's supported operator authority
setup. Sensor replay remains open pending that setup and a sensor adapter
binding. The first package therefore uses the candidate's built-in linear graph.
