#!/usr/bin/env python3
"""Reference structural and semantic validator for EVR-01D certificates."""

from __future__ import annotations

import hashlib
import json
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


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def sha256_value(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def normalized_digest_value(digest: dict[str, str]) -> str:
    value = digest["value"]
    if ":" in value:
        return value.split(":", 1)[1]
    return value


def semantic_errors(cert: dict[str, Any], strict_digests: bool) -> list[str]:
    errors: list[str] = []
    payload = cert["payload"]
    verdict = payload["verdict"]

    manifest = payload["artifact_manifest"]
    artifact_ids = [item["artifact_id"] for item in manifest]
    artifact_paths = [item["path"] for item in manifest]

    if artifact_ids != sorted(artifact_ids):
        errors.append("artifact_manifest must be sorted by artifact_id")

    if len(artifact_ids) != len(set(artifact_ids)):
        errors.append("artifact_manifest contains duplicate artifact_id values")

    if len(artifact_paths) != len(set(artifact_paths)):
        errors.append("artifact_manifest contains duplicate paths")

    if any(
        Path(path).is_absolute() or ".." in Path(path).parts or "\\" in path
        for path in artifact_paths
    ):
        errors.append("artifact_manifest contains an unsafe path")

    by_id = {item["artifact_id"]: item for item in manifest}

    bindings = [
        verdict["verdict_artifact"],
        *verdict["evidence_artifacts"],
        *verdict["finding_artifacts"],
        *verdict["condition_artifacts"],
        *verdict["residual_artifacts"],
    ]
    for binding in bindings:
        target = by_id.get(binding["artifact_id"])
        if target is None:
            errors.append(
                f"verdict references artifact absent from manifest: {binding['artifact_id']}"
            )
        elif target["artifact_type"] != binding["artifact_type"]:
            errors.append(
                f"artifact type mismatch for {binding['artifact_id']}"
            )
        elif target["digest"] != binding["digest"]:
            errors.append(
                f"artifact digest mismatch for {binding['artifact_id']}"
            )

    if verdict["class"] == "PASS_WITH_CONDITIONS" and not verdict["condition_artifacts"]:
        errors.append("PASS_WITH_CONDITIONS requires condition_artifacts")

    if verdict["class"] == "PASS_WITH_DEBT" and not verdict["residual_artifacts"]:
        errors.append("PASS_WITH_DEBT requires residual_artifacts")

    if payload["reviewer"]["independence_declared"] is not True:
        errors.append("independent review certificate requires independence_declared=true")

    reviewer_signatures = [
        sig for sig in cert["signatures"] if sig["role"] == "REVIEWER"
    ]
    if not reviewer_signatures:
        errors.append("at least one REVIEWER signature is required")

    payload_digest = cert["payload_digest"]
    for sig in cert["signatures"]:
        if sig["signed_payload_digest"] != payload_digest:
            errors.append(
                f"{sig['signature_id']} does not bind payload_digest"
            )

    for anchor in payload["anchors"]:
        if anchor["anchored_digest"] != payload_digest:
            errors.append(
                f"anchor {anchor['entry_id']} does not bind payload_digest"
            )

    if strict_digests:
        actual_payload = sha256_value(payload)
        declared_payload = normalized_digest_value(payload_digest)
        if actual_payload != declared_payload:
            errors.append(
                f"payload digest mismatch: declared {declared_payload}, actual {actual_payload}"
            )

        manifest_projection = [
            {
                "artifact_id": item["artifact_id"],
                "artifact_type": item["artifact_type"],
                "digest": item["digest"],
                "path": item["path"],
            }
            for item in manifest
        ]
        actual_root = sha256_value(manifest_projection)
        declared_root = normalized_digest_value(payload["artifact_set_root"])
        if actual_root != declared_root:
            errors.append(
                f"artifact_set_root mismatch: declared {declared_root}, actual {actual_root}"
            )

    return errors


def main() -> int:
    if len(sys.argv) not in {3, 4}:
        print(
            f"Usage: {sys.argv[0]} SCHEMA.json CERTIFICATE.json [--strict-digests]",
            file=sys.stderr,
        )
        return 2

    strict_digests = len(sys.argv) == 4 and sys.argv[3] == "--strict-digests"
    schema_path = Path(sys.argv[1])
    certificate_path = Path(sys.argv[2])

    try:
        schema = load_json(schema_path)
        certificate = load_json(certificate_path)
    except (OSError, json.JSONDecodeError, DuplicateKeyError) as exc:
        print(f"INVALID JSON: {exc}", file=sys.stderr)
        return 1

    validator = Draft202012Validator(
        schema,
        format_checker=FormatChecker(),
    )
    schema_errors = sorted(
        validator.iter_errors(certificate),
        key=lambda error: list(error.absolute_path),
    )

    if schema_errors:
        for error in schema_errors:
            where = ".".join(str(part) for part in error.absolute_path) or "<root>"
            print(f"SCHEMA ERROR [{where}]: {error.message}", file=sys.stderr)
        return 1

    errors = semantic_errors(certificate, strict_digests)
    if errors:
        for error in errors:
            print(f"SEMANTIC ERROR: {error}", file=sys.stderr)
        return 1

    print(f"VALID EVR-01D CERTIFICATE: {certificate_path}")
    if not strict_digests:
        print("NOTE: structural mode; digest bytes were not recomputed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
