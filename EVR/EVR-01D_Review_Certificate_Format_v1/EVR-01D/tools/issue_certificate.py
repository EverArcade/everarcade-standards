#!/usr/bin/env python3
"""Issue a deterministic EVR-01D test certificate from a review input."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from canonical_json import load
from generate_suite import certificate, finalize
from validate_certificate import validate_bytes


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--review", help="JSON object containing verdict")
    parser.add_argument("--output", required=True)
    parser.add_argument("--deterministic-fixture", action="store_true")
    args = parser.parse_args()
    if not args.deterministic_fixture:
        if not args.review:
            parser.error("--review is required outside deterministic fixture mode")
        review = load(args.review)
        if review.get("verdict") not in {
            "PASS", "PASS_WITH_DEBT", "PASS_WITH_CONDITIONS", "FAIL", "BLOCKED"
        }:
            raise SystemExit("invalid review verdict")
        issued = certificate(review["verdict"])
    else:
        issued = certificate()
    finalize(issued)
    encoded = json.dumps(issued, indent=2, sort_keys=True) + "\n"
    if not validate_bytes(encoded.encode())["valid"]:
        raise SystemExit("refusing to issue invalid certificate")
    Path(args.output).write_text(encoded, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
