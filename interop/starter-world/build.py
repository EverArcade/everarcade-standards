"""Materialize a pinned graph starter and verify it using the pinned runtime."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
LOCK = json.loads((HERE / "world.lock.json").read_text())


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def verify_hash(content, expected, label):
    if sha256(content).hexdigest() != expected:
        raise SystemExit(f"SHA-256 mismatch: {label}")


def check_modules():
    catalog = LOCK["modules"]
    if len(catalog) != 40:
        raise SystemExit("Unexpected module count")
    for module, record in catalog.items():
        verify_hash((HERE.parents[1] / record["path"]).read_bytes(), record["sha256"], module)
        if set(record["dependencies"]) - catalog.keys():
            raise SystemExit(f"Unresolved catalog dependency: {module}")
    required = set(LOCK["starter"]["required_modules"])
    for module in required:
        if module not in catalog or set(catalog[module]["dependencies"]) - required:
            raise SystemExit(f"Unresolved starter dependency: {module}")


def build(runtime, output):
    check_modules()
    pin = LOCK["runtime"]
    for key, revision in (("commit", "HEAD"), ("tree", "HEAD^{tree}")):
        if git(runtime, "rev-parse", revision).decode().strip() != pin[key]:
            raise SystemExit(f"Runtime {key} mismatch")
    if git(runtime, "status", "--porcelain", "--untracked-files=all").strip():
        raise SystemExit("Runtime checkout contains working-tree changes")
    verify_hash((runtime / "Cargo.lock").read_bytes(), pin["cargo_lock_sha256"], "Cargo.lock")
    starter = LOCK["starter"]
    files = {}
    for name, expected in starter["files"].items():
        source = f"{starter['package_directory']}/{name}"
        files[name] = git(runtime, "show", f"HEAD:{source}")
        verify_hash(files[name], expected, source)
    output.mkdir(parents=False, exist_ok=False)
    package = output / "world"
    package.mkdir()
    for name, payload in files.items():
        destination = output if name == "input.json" else package
        (destination / name).write_bytes(payload)
    (output / "world.lock.json").write_bytes((HERE / "world.lock.json").read_bytes())

    target = output / "target"
    subprocess.run(["cargo", f"+{pin['rust']}", "build", "--offline", "--locked",
                    "-p", "graph-cli", "--target-dir", str(target)], cwd=runtime, check=True)
    binary = target / "debug/everarcade-graph"
    commands = {
        "package": ["validate-package", str(package)],
        "graph": ["validate-graph", str(package / "graph.json")],
        "independent_static_verifier": ["verify-independent", str(package / "graph.json")],
    }
    reports = {}
    for label, arguments in commands.items():
        payload = subprocess.check_output([str(binary), *arguments, "--json"], cwd=runtime)
        reports[label] = json.loads(payload)
        (output / f"{label}.json").write_bytes(payload)
    if reports["package"].get("valid") is not True:
        raise SystemExit("Package validation failed")
    primary = reports["graph"]
    independent = reports["independent_static_verifier"]
    if (primary.get("result") != "READY" or independent.get("result") != "READY"
            or primary.get("graph_digest") != independent.get("graph_digest")):
        raise SystemExit("Static validators disagreed or refused")
    receipt = {"runtime_commit": pin["commit"], "runtime_tree": pin["tree"],
               "lock_sha256": sha256((output / "world.lock.json").read_bytes()).hexdigest(),
               "package_files": starter["files"], "graph_digest": primary["graph_digest"],
               "package_validation": "PASS", "static_validator_agreement": "PASS",
               "runtime_replay": "NOT_RUN", "independent_builder": "NOT_RUN"}
    (output / "receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("runtime", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.runtime.resolve(), args.output.resolve())
