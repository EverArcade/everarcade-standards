"""Execute the fixed cases and print deterministic evidence."""
from hashlib import sha256
import json
from pathlib import Path

from reference import World, fork, package_outcome, resolve, upgrade

ROOT = Path(__file__).resolve().parent
MODULES = {
    "world-package": "5ff6988cbc5d9faedee1c15e553fa1bbe633eb0d0ac39466dbbff01ac8ea85f4",
    "world-identity": "4176582be336e5575cbdc826bb273349189e470095c90f7cb11bb98fbd36b74a",
    "profiles": "fcd608b75f942dc9c90ee94aedccbd67f8d174d58ce50c0bc2f99abed0077194",
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def cases():
    content = b"synthetic-world-package"
    bound = sha256(content).hexdigest()
    supported = {"fixture-runtime-v1"}
    for identifier, payload, runtime, declared, expected in (
        ("intact", content, "fixture-runtime-v1", False, "accepted"),
        ("changed-bytes", content + b"!", "fixture-runtime-v1", False, "digest-mismatch"),
        ("unsupported-runtime", content, "fixture-runtime-v2", False, "unsupported-runtime"),
        ("no-overdraw-declaration", content, "fixture-runtime-v1", True, "declared-only"),
    ):
        yield "world-package", identifier, package_outcome(
            payload, bound, runtime, supported, declared), expected

    world = World("world-a", "rev-1", "fixture-controller")
    for identifier, subject, predecessor, actor, expected in (
        ("authorized-upgrade", "world-a", "rev-1", world.controller,
         World("world-a", "rev-2", world.controller)),
        ("unauthorized-upgrade", "world-a", "rev-1", "other", "unauthorized"),
        ("cross-world-substitution", "world-b", "rev-1", world.controller, "wrong-world"),
        ("stale-predecessor", "world-a", "rev-0", world.controller, "wrong-predecessor"),
    ):
        yield "world-identity", identifier, upgrade(
            world, identifier=subject, predecessor=predecessor,
            controller=actor, revision="rev-2"), expected
    yield "world-identity", "fork-lineage", fork(world, "world-b", "new-controller"), (
        World("world-b", "rev-1", "new-controller"), ("world-a", "rev-1"))
    yield "world-identity", "fork-reuses-source-id", fork(world, "world-a", "other"), "fork-id-conflict"

    dependencies = {"world-identity"}
    for identifier, version, required, permit, installed, expected in (
        ("shared-version", "1.2", {"replay"}, True, dependencies, "1.2"),
        ("unsupported-major", "2.0", {"replay"}, True, dependencies, "unsupported-version"),
        ("unknown-required", "1.2", {"unknown"}, True, dependencies, "required-feature-unknown"),
        ("missing-dependency", "1.2", {"replay"}, True, set(), "missing-dependency"),
        ("optional-omission", "1.2", {"replay"}, True, dependencies, "1.2"),
        ("omission-forbidden", "1.2", {"replay"}, False, dependencies, "optional-omission-forbidden"),
    ):
        optional = set() if identifier == "shared-version" else {"preview"}
        yield "profiles", identifier, resolve(version, {"1.2"}, required, optional, {"replay"},
                                               dependencies, installed, permit), expected


def main():
    for name, expected in MODULES.items():
        if digest(ROOT.parent.parent / "modules" / f"{name}.md") != expected:
            raise SystemExit(f"Pinned source changed: {name}")
    results = []
    for module, name, actual, expected in cases():
        if actual != expected:
            raise SystemExit(f"{module}/{name}: expected {expected!r}, got {actual!r}")
        results.append({"module": module, "case": name, "result": "PASS"})
    print(json.dumps({"source_commit": "4309bff0a00c27efe4ad3e3386106213e8c41df2",
                      "scope": "synthetic semantic reference",
                      "module_sha256": MODULES,
                      "implementation_sha256": {p: digest(ROOT / p) for p in ("reference.py", "verify.py")},
                      "results": results}, indent=2))


if __name__ == "__main__":
    main()
