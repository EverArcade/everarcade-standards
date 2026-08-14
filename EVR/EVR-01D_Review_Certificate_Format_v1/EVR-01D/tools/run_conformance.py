#!/usr/bin/env python3
"""Discover and execute every EVR-01D fixture through the shipped validator."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from canonical_json import load

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "tools" / "validate_certificate.py"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-output")
    args = parser.parse_args()
    index = load(ROOT / "conformance" / "fixture-index.json")
    discovered = sorted(
        f"{kind}/{path.name}"
        for kind in ("valid", "invalid")
        for path in (ROOT / "fixtures" / kind).glob("*.json")
    )
    declared = sorted(item["path"] for item in index["fixtures"])
    records = []
    if discovered != declared:
        records.append({"fixture": "<inventory>", "expected": declared, "observed": discovered,
                        "passed": False, "exit_code": 1})
    expected = {item["path"]: item["expected"] for item in index["fixtures"]}
    for relative in discovered:
        path = ROOT / "fixtures" / relative
        completed = subprocess.run(
            [sys.executable, str(VALIDATOR), str(path)],
            capture_output=True, text=True, check=False,
        )
        try:
            output = json.loads(completed.stdout)
            observed = output["code"]
        except (json.JSONDecodeError, KeyError):
            observed = "NO_STRUCTURED_RESULT"
        records.append({"fixture": relative, "expected": expected.get(relative),
                        "observed": observed, "exit_code": completed.returncode,
                        "passed": observed == expected.get(relative)})
    unexpected_valid_failures = sum(
        not item["passed"] for item in records if item["fixture"].startswith("valid/")
    )
    unexpected_hostile_passes = sum(
        not item["passed"] for item in records if item["fixture"].startswith("invalid/")
    )
    output = {
        "standard": "EVR-01D",
        "version": "1.0.0-rc.1",
        "records": records,
        "totals": {
            "declared": len(declared),
            "discovered": len(discovered),
            "executed": len([r for r in records if r["fixture"] != "<inventory>"]),
            "valid": len([p for p in discovered if p.startswith("valid/")]),
            "hostile": len([p for p in discovered if p.startswith("invalid/")]),
            "passed": sum(item["passed"] for item in records),
            "unexpected_valid_failures": unexpected_valid_failures,
            "unexpected_hostile_passes": unexpected_hostile_passes,
        },
    }
    encoded = json.dumps(output, indent=2, sort_keys=True)
    if args.json_output:
        Path(args.json_output).write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    return 0 if not unexpected_valid_failures and not unexpected_hostile_passes and discovered == declared else 1


if __name__ == "__main__":
    raise SystemExit(main())
