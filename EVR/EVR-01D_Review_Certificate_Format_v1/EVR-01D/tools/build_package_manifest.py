#!/usr/bin/env python3
"""Build deterministic EVR-01D MANIFEST.json and SHA256SUMS."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_PARTS = {"__pycache__", ".pytest_cache"}


def files() -> list[Path]:
    return sorted(
        path for path in ROOT.rglob("*")
        if path.is_file()
        and not any(part in EXCLUDED_PARTS for part in path.parts)
        and path.name not in {"MANIFEST.json", "SHA256SUMS"}
    )


def main() -> int:
    entries = []
    for path in files():
        raw = path.read_bytes()
        entries.append({
            "path": path.relative_to(ROOT).as_posix(),
            "byte_length": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
        })
    manifest = {
        "standard": "EVR-01D",
        "version": "1.0.0-rc.1",
        "profile": "evr-package-manifest.v1",
        "file_count": len(entries),
        "entries": entries,
        "self_reference_policy": {
            "MANIFEST.json": "Bound by SHA256SUMS; excluded from its own entry list",
            "SHA256SUMS": "Self-excluded checksum manifest",
        },
    }
    (ROOT / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    checksum_paths = files() + [ROOT / "MANIFEST.json"]
    lines = [
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}"
        for path in sorted(checksum_paths)
    ]
    (ROOT / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
