#!/usr/bin/env python3
"""Offline EVR-ENG-01 evidence validator; never executes subject code."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "ENG-CORE": {"F02", "F05", "F08"},
    "ENG-VERIFIED": {"F01", "F02", "F04", "F05", "F08"},
    "ENG-CRITICAL": {"F01", "F02", "F03", "F04", "F05", "F07", "F08", "F09"},
}

def check(path, artifact_root=None, evr01a_schema=None):
    try:
        doc = json.loads(Path(path).read_text())
        schema = json.loads((ROOT / "schema/conformance.schema.json").read_text())
    except (OSError, ValueError) as exc:
        return [f"input: {exc}"]
    errors = [f"schema: {e.message}" for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(doc)]
    if errors:
        return errors
    if doc["status"] != "PASS":
        errors.append("overall status not PASS")
    if doc["reviewer_disposition"] != "APPROVED":
        errors.append("reviewer not approved")
    checks = {}
    for item in doc["invariant_checks"]:
        if item["id"] in checks:
            errors.append("duplicate invariant " + item["id"])
        checks[item["id"]] = item
        if item["status"] == "PASS" and not item["evidence_ref"]:
            errors.append("missing evidence " + item["id"])
    mandatory = set(REQUIRED[doc["profile"]])
    if doc.get("cross_platform_claim"):
        mandatory.add("F06")
    if doc.get("performance_claim"):
        mandatory.add("F10")
    for name in sorted(mandatory):
        if name not in checks or checks[name]["status"] != "PASS":
            errors.append("mandatory invariant not PASS: " + name)
    for item in doc["test_runs"]:
        if item["status"] == "FAIL":
            errors.append("test failed: " + item["id"])
        if item["status"] == "PASS" and not item["evidence_ref"]:
            errors.append("test evidence missing: " + item["id"])
    for ex in doc["exceptions"]:
        if not ex["approval_ref"]:
            errors.append("unapproved exception " + ex["rule_id"])
    base = Path(artifact_root).resolve() if artifact_root else None
    for item in doc["artifact_digests"]:
        if base is None:
            errors.append("artifact root required")
            break
        original = base / item["path"]
        target = original.resolve()
        if not target.is_relative_to(base) or original.is_symlink() or not target.is_file():
            errors.append("missing or unsafe artifact: " + item["path"])
        elif hashlib.sha256(target.read_bytes()).hexdigest() != item["sha256"]:
            errors.append("artifact digest mismatch: " + item["path"])
    if doc.get("evr01a_record_path"):
        if not evr01a_schema:
            errors.append("EVR-01A schema required for linked record")
        else:
            base = base or Path(path).resolve().parent
            original = base / doc["evr01a_record_path"]
            target = original.resolve()
            if not target.is_relative_to(base) or original.is_symlink() or not target.is_file():
                errors.append("EVR-01A record missing or unsafe")
            else:
                try:
                    evr_schema = json.loads(Path(evr01a_schema).read_text())
                    evr_doc = json.loads(target.read_text())
                    errors += ["EVR-01A: " + e.message for e in Draft202012Validator(evr_schema, format_checker=FormatChecker()).iter_errors(evr_doc)]
                except (OSError, ValueError) as exc:
                    errors.append(f"EVR-01A input: {exc}")
    return errors

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("record")
    parser.add_argument("--artifact-root")
    parser.add_argument("--evr01a-schema")
    args = parser.parse_args()
    errors = check(args.record, args.artifact_root, args.evr01a_schema)
    print(json.dumps({"verdict": "FAIL" if errors else "PASS", "errors": errors}, indent=2))
    sys.exit(bool(errors))
