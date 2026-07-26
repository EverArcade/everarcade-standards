#!/usr/bin/env python3
"""Complete EVR-01D release-candidate validator."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker, RefResolver

from canonical_json import DuplicateKeyError, UnsupportedNumberError, dumps, load, loads
from compute_artifact_root import ManifestError, compute_root
from compute_payload_digest import digest_payload
from validate_lineage import LineageError, validate_lineage
from verify_certificate_signature import SignatureError, verify_signatures

PACKAGE = Path(__file__).resolve().parents[1]
SCHEMA = PACKAGE / "schema" / "evr-review-certificate.v1.schema.json"
KEYS = PACKAGE / "fixtures" / "test-keys.json"
KNOWN_EXTENSIONS = {"org.everarcade.evr.note"}
SUPPORTED_ANCHORS = {"XRPL", "XAHAU"}


def result(code: str, valid: bool = False, details: list[str] | None = None,
           warnings: list[str] | None = None) -> dict[str, Any]:
    return {
        "standard": "EVR-01D",
        "version": "1.0.0-rc.1",
        "valid": valid,
        "code": code,
        "details": details or [],
        "warnings": warnings or [],
    }


def _schema_validator() -> Draft202012Validator:
    schema = load(SCHEMA)
    store = {}
    for path in (PACKAGE / "schema").glob("*.json"):
        item = load(path)
        store[item["$id"]] = item
        store[path.name] = item
        store[path.resolve().as_uri()] = item
    return Draft202012Validator(
        schema,
        resolver=RefResolver.from_schema(schema, store=store),
        format_checker=FormatChecker(),
    )


def _subject_valid(subject: dict[str, Any]) -> bool:
    subject_type = subject["type"]
    bindings = subject["bindings"]
    required = {
        "REPOSITORY": {"repository", "commit", "tree"},
        "COMMIT": {"repository", "commit", "tree"},
        "RELEASE": {"repository", "commit", "release"},
        "PACKAGE": {"package_digest", "manifest_digest"},
        "ARTIFACT_SET": {"artifact_root", "manifest_digest"},
        "STANDARD_CANDIDATE": {"repository", "commit", "tree", "standard_id"},
        "WORLD_PACKAGE": {"package_digest", "manifest_digest", "world_id"},
        "OTHER": {"content_digest"},
    }[subject_type]
    return required.issubset(bindings)


def _verdict_valid(verdict: dict[str, Any]) -> bool:
    value = verdict["value"]
    debt = verdict.get("debt", [])
    conditions = verdict.get("conditions", [])
    findings = verdict.get("findings", [])
    if value == "PASS":
        return not debt and not any(c.get("blocking") and c.get("status") == "OPEN" for c in conditions)
    if value == "PASS_WITH_DEBT":
        return bool(debt) and not conditions
    if value == "PASS_WITH_CONDITIONS":
        return bool(conditions)
    if value == "FAIL":
        return any(f.get("severity") == "BLOCKING" for f in findings)
    if value == "BLOCKED":
        return bool(verdict.get("blocking_reason"))
    return False


def _manifest_valid(manifest: dict[str, Any]) -> tuple[bool, str]:
    for entry in manifest["entries"]:
        try:
            raw = base64.b64decode(entry["content_base64"], validate=True)
        except ValueError:
            return False, "invalid artifact bytes"
        if len(raw) != entry["byte_length"]:
            return False, "wrong byte length"
        if hashlib.sha256(raw).hexdigest() != entry["digest"]["value"]:
            return False, "artifact digest mismatch"
    try:
        computed = compute_root(manifest)
    except (ManifestError, KeyError, TypeError) as error:
        return False, str(error)
    if computed != manifest["artifact_root"]["value"]:
        return False, "artifact root mismatch"
    manifest_copy = {k: v for k, v in manifest.items() if k != "manifest_digest"}
    calculated = hashlib.sha256(
        dumps(manifest_copy).encode("utf-8")
    ).hexdigest()
    if calculated != manifest["manifest_digest"]["value"]:
        return False, "manifest digest mismatch"
    return True, ""


def validate_bytes(raw: bytes) -> dict[str, Any]:
    try:
        certificate = loads(raw)
    except DuplicateKeyError as error:
        return result("DUPLICATE_JSON_KEY", details=[str(error)])
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        return result("INVALID_JSON", details=[str(error)])
    except UnsupportedNumberError as error:
        return result("NON_CANONICAL_PAYLOAD", details=[str(error)])
    try:
        if not isinstance(certificate, dict):
            return result("INVALID_SCHEMA", details=["root is not an object"])
        if certificate.get("version") != "1.0.0-rc.1":
            return result("UNSUPPORTED_VERSION")
        errors = sorted(_schema_validator().iter_errors(certificate), key=lambda e: list(e.path))
        if errors:
            return result("INVALID_SCHEMA", details=[errors[0].message])
        payload = certificate["payload"]
        if certificate["payload_canonical"] != dumps(payload):
            return result("NON_CANONICAL_PAYLOAD")
        if certificate["payload_digest"] != digest_payload(payload):
            return result("INVALID_PAYLOAD_DIGEST")
        if not _subject_valid(payload["subject"]):
            return result("INVALID_SCHEMA", details=["subject binding incomplete"])
        manifest_ok, manifest_error = _manifest_valid(payload["artifact_manifest"])
        if not manifest_ok:
            if "root" in manifest_error:
                return result("INVALID_ARTIFACT_ROOT", details=[manifest_error])
            return result("INVALID_ARTIFACT_MANIFEST", details=[manifest_error])
        if payload["artifact_root"] != payload["artifact_manifest"]["artifact_root"]:
            return result("INVALID_ARTIFACT_ROOT")
        if payload["evidence"]["artifact_manifest_digest"] != payload["artifact_manifest"]["manifest_digest"]:
            return result("INVALID_ARTIFACT_MANIFEST", details=["evidence manifest mismatch"])
        if not _verdict_valid(payload["verdict"]):
            return result("INVALID_VERDICT")
        extensions = certificate.get("extensions", {})
        for name, extension in extensions.items():
            if extension.get("critical") and name not in KNOWN_EXTENSIONS:
                return result("UNKNOWN_CRITICAL_EXTENSION", details=[name])
        warnings = []
        for anchor in certificate.get("anchors", []):
            if anchor["network"] not in SUPPORTED_ANCHORS:
                return result("ANCHOR_UNVERIFIED", details=["unsupported network"])
            target = anchor["target_digest"]
            expected = certificate["payload_digest"] if anchor["target_type"] == "PAYLOAD_DIGEST" else None
            if expected is None or target != expected:
                return result("ANCHOR_UNVERIFIED", details=["anchor target mismatch"])
            warnings.append(f"{anchor['network']} anchor structurally valid; network confirmation not performed")
        try:
            verify_signatures(certificate, KEYS)
        except SignatureError as error:
            message = str(error)
            if "unsupported" in message:
                return result("UNSUPPORTED_SIGNATURE_PROFILE", details=[message])
            if "missing" in message:
                return result("MISSING_REQUIRED_SIGNATURE", details=[message])
            return result("INVALID_SIGNATURE", details=[message])
        try:
            state = validate_lineage(certificate)
        except (LineageError, ValueError) as error:
            return result("INVALID_LINEAGE", details=[str(error)])
        if state in ("REVOKED", "SUPERSEDED"):
            return result(state, valid=True, warnings=warnings)
        return result("VALID", valid=True, warnings=warnings)
    except Exception as error:  # Defensive boundary; explicitly tested.
        return result("INTERNAL_ERROR", details=[f"{type(error).__name__}: {error}"])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate")
    parser.add_argument("--output")
    args = parser.parse_args()
    try:
        raw = Path(args.certificate).read_bytes()
    except OSError as error:
        output = result("INVALID_JSON", details=[str(error)])
    else:
        output = validate_bytes(raw)
    encoded = json.dumps(output, sort_keys=True)
    if args.output:
        Path(args.output).write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    return 0 if output["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
