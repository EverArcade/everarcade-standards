#!/usr/bin/env python3
"""EVR-01D certificate lifecycle and lineage validation."""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from typing import Any

from canonical_json import load


class LineageError(ValueError):
    pass


def _time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def validate_lineage(certificate: dict[str, Any], registry: dict[str, Any] | None = None) -> str:
    status = certificate["payload"]["lifecycle"]["status"]
    lineage = certificate["payload"].get("lineage", {})
    revocation = certificate["payload"].get("revocation")
    if status == "REVOKED":
        if not revocation or not revocation.get("authorized"):
            raise LineageError("unauthorized or missing revocation")
        if _time(revocation["revoked_at"]) < _time(certificate["payload"]["review"]["completed_at"]):
            raise LineageError("revocation predates issuance")
        return "REVOKED"
    if revocation is not None:
        raise LineageError("revocation on non-revoked certificate")
    if status == "SUPERSEDED":
        if not lineage.get("successor_certificate_id"):
            raise LineageError("missing successor")
        return "SUPERSEDED"
    if lineage.get("successor_certificate_id"):
        raise LineageError("successor contradicts active state")
    if registry:
        graph = {
            cid: item.get("payload", {}).get("lineage", {}).get("successor_certificate_id")
            for cid, item in registry.items()
        }
        for start in graph:
            seen = set()
            current = start
            while current:
                if current in seen:
                    raise LineageError("cycle")
                seen.add(current)
                current = graph.get(current)
    return "VALID"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate")
    args = parser.parse_args()
    try:
        state = validate_lineage(load(args.certificate))
    except (LineageError, KeyError, ValueError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 1
    print(json.dumps({"valid": True, "state": state}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
