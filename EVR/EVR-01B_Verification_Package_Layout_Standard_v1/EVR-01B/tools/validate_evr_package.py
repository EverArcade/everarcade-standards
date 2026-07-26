#!/usr/bin/env python3
"""Reference validator for EVR-01B package manifests and directory layouts."""

from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("ERROR: install jsonschema with: python -m pip install jsonschema", file=sys.stderr)
    raise SystemExit(2)


class DuplicateKeyError(ValueError):
    pass


def reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise DuplicateKeyError(f"duplicate JSON key: {key}")
        out[key] = value
    return out


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=reject_duplicate_keys)


def is_safe_relative(path: str) -> bool:
    p = Path(path)
    return (
        not p.is_absolute()
        and ".." not in p.parts
        and "\\" not in path
        and "\x00" not in path
    )


def semantic_errors(manifest: dict[str, Any], package_root: Path | None) -> list[str]:
    errors: list[str] = []

    required_roots = {
        "README.md", "HANDOFF.md", "CANDIDATE-RECORD.md", "RELEASE-RECORD.md",
        "VERIFICATION-INSTRUCTIONS.md", "ACCEPTANCE-CRITERIA.md",
        "PACKAGE-MANIFEST.json", "SHA256SUMS"
    }
    if manifest["signing"]["status"] == "SIGNED":
        required_roots.add("SHA256SUMS.minisig")

    declared = set(manifest["required_root_files"])
    missing_declarations = sorted(required_roots - declared)
    if missing_declarations:
        errors.append(
            "missing required root declarations: " + ", ".join(missing_declarations)
        )

    canonical_dirs = {
        "candidate/", "verification/", "fixtures/", "schemas/",
        "expected-results/", "evidence/", "reviewer-evidence/",
        "reports/", "provenance/"
    }
    declared_dirs = {item["path"] for item in manifest["directories"]}
    missing_dirs = sorted(canonical_dirs - declared_dirs)
    if missing_dirs:
        errors.append("missing canonical directories: " + ", ".join(missing_dirs))

    reviewer_entries = [
        item for item in manifest["directories"]
        if item["path"] == "reviewer-evidence/"
    ]
    if not reviewer_entries or reviewer_entries[0]["mutable"] is not True:
        errors.append("reviewer-evidence/ must be declared mutable")

    if "reviewer-evidence/" not in manifest["mutable_paths"]:
        errors.append("reviewer-evidence/ must be listed in mutable_paths")

    if "reviewer-evidence/" in manifest["protected_paths"]:
        errors.append("reviewer-evidence/ must not be protected at publication")

    if manifest["network_policy"] == "OFFLINE_REQUIRED":
        networked = [
            ep["entry_id"]
            for ep in manifest["verification_entry_points"]
            if ep["network_access"]
        ]
        if networked:
            errors.append(
                "OFFLINE_REQUIRED conflicts with networked entry points: "
                + ", ".join(networked)
            )

    primary = [ep for ep in manifest["verification_entry_points"] if ep["primary"]]
    if len(primary) != 1:
        errors.append("exactly one verification entry point must be primary")

    for path in (
        manifest["required_root_files"]
        + manifest["protected_paths"]
        + manifest["mutable_paths"]
        + manifest["checksum"]["exclusions"]
    ):
        if not is_safe_relative(path):
            errors.append(f"unsafe path: {path}")

    if package_root is not None:
        for path in manifest["required_root_files"]:
            if not (package_root / path).is_file():
                errors.append(f"required root file missing: {path}")

        for item in manifest["directories"]:
            if item["required"] and not (package_root / item["path"]).is_dir():
                errors.append(f"required directory missing: {item['path']}")

        for ep in manifest["verification_entry_points"]:
            if not (package_root / ep["path"]).is_file():
                errors.append(f"verification entry point missing: {ep['path']}")

        reviewer_dir = package_root / "reviewer-evidence"
        if reviewer_dir.exists():
            populated = [
                p for p in reviewer_dir.rglob("*")
                if p.is_file() and p.name != ".gitkeep"
            ]
            if populated:
                errors.append("reviewer-evidence/ is prepopulated")

        # Reject symlinks anywhere in the package.
        for path in package_root.rglob("*"):
            if path.is_symlink():
                errors.append(f"symlink prohibited: {path.relative_to(package_root)}")

    return errors


def main() -> int:
    if len(sys.argv) not in {3, 4}:
        print(
            f"Usage: {sys.argv[0]} SCHEMA.json MANIFEST.json [PACKAGE_ROOT]",
            file=sys.stderr,
        )
        return 2

    schema_path = Path(sys.argv[1])
    manifest_path = Path(sys.argv[2])
    package_root = Path(sys.argv[3]) if len(sys.argv) == 4 else None

    try:
        schema = load_json(schema_path)
        manifest = load_json(manifest_path)
    except (OSError, json.JSONDecodeError, DuplicateKeyError) as exc:
        print(f"INVALID JSON: {exc}", file=sys.stderr)
        return 1

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    schema_errors = sorted(
        validator.iter_errors(manifest),
        key=lambda err: list(err.absolute_path),
    )
    if schema_errors:
        for error in schema_errors:
            where = ".".join(str(p) for p in error.absolute_path) or "<root>"
            print(f"SCHEMA ERROR [{where}]: {error.message}", file=sys.stderr)
        return 1

    errors = semantic_errors(manifest, package_root)
    if errors:
        for error in errors:
            print(f"SEMANTIC ERROR: {error}", file=sys.stderr)
        return 1

    print(f"VALID EVR-01B PACKAGE MANIFEST: {manifest_path}")
    if package_root:
        print(f"VALID EVR-01B PACKAGE LAYOUT: {package_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
