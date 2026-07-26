#!/usr/bin/env python3
"""Validate artifact entries and compute the EVR-01D artifact root."""

from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
from pathlib import Path, PurePosixPath
from typing import Any

from canonical_json import canonical_bytes, load


class ManifestError(ValueError):
    pass


def normalize_path(value: str) -> str:
    if not value or "\\" in value or value.startswith("/") or "\x00" in value:
        raise ManifestError("invalid path")
    normalized = posixpath.normpath(value)
    if normalized in (".", "..") or normalized.startswith("../") or normalized != value:
        raise ManifestError("non-normal path")
    if any(part in ("", ".", "..") for part in PurePosixPath(value).parts):
        raise ManifestError("unsafe path")
    return normalized


def compute_root(manifest: dict[str, Any], artifacts_dir: Path | None = None) -> str:
    entries = manifest.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ManifestError("empty manifest")
    paths: set[str] = set()
    identities: set[str] = set()
    normalized_entries = []
    for entry in entries:
        path = normalize_path(entry["path"])
        identity = entry["artifact_id"]
        if path in paths or identity in identities:
            raise ManifestError("duplicate entry")
        paths.add(path)
        identities.add(identity)
        if artifacts_dir is not None:
            target = artifacts_dir / path
            data = target.read_bytes()
            if len(data) != entry["byte_length"]:
                raise ManifestError("byte length mismatch")
            if hashlib.sha256(data).hexdigest() != entry["digest"]["value"]:
                raise ManifestError("artifact digest mismatch")
        normalized_entries.append(entry)
    normalized_entries.sort(key=lambda item: item["path"].encode("utf-8"))
    if manifest.get("entry_count") != len(normalized_entries):
        raise ManifestError("entry count mismatch")
    return hashlib.sha256(canonical_bytes(normalized_entries)).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest")
    parser.add_argument("--artifacts")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    manifest = load(args.manifest)
    try:
        root = compute_root(manifest, Path(args.artifacts) if args.artifacts else None)
    except (ManifestError, OSError, KeyError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 1
    output = {"computed_root": root}
    if args.verify:
        output["declared_root"] = manifest.get("artifact_root", {}).get("value")
        output["valid"] = root == output["declared_root"]
    print(json.dumps(output, sort_keys=True))
    return 0 if not args.verify or output["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
