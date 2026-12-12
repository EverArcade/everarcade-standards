"""Check the candidate inventory and execute all recorded fixture batches."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from cases import cases

ROOT = Path(__file__).resolve().parent
SOURCES = json.loads((ROOT / "sources.json").read_text())
PILOT_COVERAGE = {
    "admission-commerce": ["valid payment and join", "duplicate redemption", "offer and payment refusals"],
    "settlement": ["wrong network and issuer", "destination and amount mismatches", "duplicate and pending confirmation"],
    "treasury-policy-accounting": ["concurrent spending", "stale approvals", "partial and final refund reconciliation"],
    "twin-synchronization": ["offline commitment replay", "late and duplicate input", "correction lineage",
                             "wrong system and unit", "effect type separation and freshness"],
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def batch(name):
    data = subprocess.check_output([sys.executable, "-B", str(ROOT.parent / name / "verify.py")])
    if name in ("core", "replay") and data != (ROOT.parent / name / "evidence.json").read_bytes():
        raise SystemExit(f"{name} evidence mismatch")
    return json.loads(data)


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    expected_modules = SOURCES["modules"]
    module_paths = {p.stem: p for p in (ROOT.parent.parent / "modules").glob("*.md")}
    if len(expected_modules) != 40 or set(expected_modules) != set(module_paths):
        raise SystemExit("Corpus inventory mismatch")
    for name, pin in expected_modules.items():
        if digest(module_paths[name]) != pin["source_sha256"]:
            raise SystemExit(f"Module source changed: {name}")

    results = {}
    for module, name, (actual, expected) in cases():
        if name in results.get(module, []):
            raise SystemExit(f"Duplicate fixture name: {module}/{name}")
        if actual != expected:
            raise SystemExit(f"{module}/{name}: expected {expected!r}; got {actual!r}")
        results.setdefault(module, []).append(name)
    baseline = Counter()
    for name in ("core", "replay"):
        baseline.update(case["module"] for case in batch(name)["results"])
    pilots = batch("pilots")
    if pilots["paid_cases_passed"] != 6 or pilots["sensor"] != {
        "baseline_passed": 6, "duplicate_negative_control": "caught", "generated_passed": 1
    }:
        raise SystemExit("Pilot coverage mismatch")
    if set(results) & set(baseline) or set(results) & PILOT_COVERAGE.keys():
        raise SystemExit("Module coverage assigned twice")
    if set(results) | set(baseline) | PILOT_COVERAGE.keys() != set(expected_modules):
        raise SystemExit("Fixture coverage does not span the corpus")
    coverage = {}
    for name in sorted(expected_modules):
        if name in results:
            coverage[name] = {"batch": "corpus", "cases": results[name]}
        elif name in baseline:
            coverage[name] = {"batch": "core or replay", "passed": baseline[name]}
        else:
            coverage[name] = {"batch": "pilots", "checked_slices": PILOT_COVERAGE[name]}
    print(json.dumps({"source_commit": SOURCES["source_commit"],
                      "scope": "synthetic semantic baselines",
                      "source_sha256": digest(ROOT / "sources.json"),
                      "implementation_sha256": {p: digest(ROOT / p) for p in ("verify.py", "cases.py", "reference.py")},
                      "modules_with_checks": len(coverage),
                      "new_cases_passed": sum(map(len, results.values())),
                      "earlier_module_cases_passed": sum(baseline.values()),
                      "pilots": pilots, "coverage": coverage}, indent=2))


if __name__ == "__main__":
    main()
