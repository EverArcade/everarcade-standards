#!/usr/bin/env python3
"""Compute or verify the EVR-01D canonical payload digest."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from canonical_json import canonical_bytes, load


def digest_payload(payload: Any) -> dict[str, str]:
    return {"algorithm": "sha256", "value": hashlib.sha256(canonical_bytes(payload)).hexdigest()}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    certificate = load(args.certificate)
    actual = digest_payload(certificate["payload"])
    output = {"computed": actual}
    if args.verify:
        output["declared"] = certificate.get("payload_digest")
        output["valid"] = actual == certificate.get("payload_digest")
    print(json.dumps(output, sort_keys=True))
    return 0 if not args.verify or output["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
