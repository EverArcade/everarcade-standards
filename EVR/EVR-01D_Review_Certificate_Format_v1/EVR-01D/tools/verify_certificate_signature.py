#!/usr/bin/env python3
"""Verify EVR-01D ED25519-RAW-v1 signature records."""

from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from canonical_json import canonical_bytes, load
from compute_payload_digest import digest_payload


class SignatureError(ValueError):
    pass


def key_registry(path: Path) -> dict[str, dict[str, str]]:
    value = load(path)
    return {item["key_id"]: item for item in value["keys"]}


def verify_signatures(certificate: dict[str, Any], registry_path: Path) -> list[dict[str, str]]:
    payload_bytes = canonical_bytes(certificate["payload"])
    payload_digest = digest_payload(certificate["payload"])
    registry = key_registry(registry_path)
    results = []
    roles = []
    for record in certificate["signatures"]:
        if record["profile"] != "ED25519-RAW-v1":
            raise SignatureError("unsupported profile")
        key = registry.get(record["key_id"])
        if key is None:
            raise SignatureError("unknown key")
        if key["role"] != record["role"] or key["signer_id"] != record["signer_id"]:
            raise SignatureError("role confusion")
        if record["signed_payload_digest"] != payload_digest:
            raise SignatureError("signed payload digest mismatch")
        try:
            Ed25519PublicKey.from_public_bytes(base64.b64decode(key["public_key"])).verify(
                base64.b64decode(record["signature"]), payload_bytes
            )
        except (ValueError, InvalidSignature) as error:
            raise SignatureError("invalid signature") from error
        roles.append(record["role"])
        results.append({"key_id": record["key_id"], "role": record["role"], "result": "VALID"})
    if "REVIEWER" not in roles:
        raise SignatureError("missing reviewer signature")
    if certificate["payload"].get("signature_policy") == "REVIEWER_AND_RELEASE_AUTHORITY":
        if "RELEASE_AUTHORITY" not in roles:
            raise SignatureError("missing release authority signature")
    if len({(r["key_id"], r["role"]) for r in certificate["signatures"]}) != len(roles):
        raise SignatureError("duplicate signature")
    return results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate")
    parser.add_argument("--keys", required=True)
    args = parser.parse_args()
    try:
        result = verify_signatures(load(args.certificate), Path(args.keys))
    except (SignatureError, OSError, KeyError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 1
    print(json.dumps({"valid": True, "signatures": result}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
