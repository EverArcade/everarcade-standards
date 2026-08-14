#!/usr/bin/env python3
"""Deterministically generate EVR-01D schemas, examples, and fixtures."""

from __future__ import annotations

import base64
import copy
import hashlib
import json
from pathlib import Path
from typing import Any

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from canonical_json import dumps
from compute_artifact_root import compute_root
from compute_payload_digest import digest_payload

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_ID = "https://standards.everarcade.org/evr/evr-01d/v1/"
DRAFT = "https://json-schema.org/draft/2020-12/schema"
DIGEST = {"type": "object", "additionalProperties": False, "required": ["algorithm", "value"],
          "properties": {"algorithm": {"const": "sha256"},
                         "value": {"type": "string", "pattern": "^[0-9a-f]{64}$"}}}


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def obj(required: list[str], properties: dict[str, Any], **extra: Any) -> dict[str, Any]:
    return {"type": "object", "additionalProperties": False, "required": required,
            "properties": properties, **extra}


def schema(name: str, title: str, body: dict[str, Any]) -> dict[str, Any]:
    return {"$schema": DRAFT, "$id": SCHEMA_ID + name, "title": title, **body}


def schemas() -> dict[str, dict[str, Any]]:
    common = schema("common-definitions.v1.schema.json", "EVR-01D common definitions", {
        "$defs": {
            "digest": DIGEST,
            "timestamp": {"type": "string", "format": "date-time"},
            "identifier": {"type": "string", "pattern": "^[A-Za-z0-9][A-Za-z0-9._:-]{2,127}$"},
        }
    })
    entry = schema("evr-artifact-entry.v1.schema.json", "Artifact entry", obj(
        ["artifact_id", "path", "media_type", "byte_length", "digest", "content_base64"],
        {"artifact_id": {"type": "string", "pattern": "^EVRART-[A-Z0-9._-]{3,96}$"},
         "path": {"type": "string", "minLength": 1, "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*\\\\).+$"},
         "media_type": {"type": "string", "minLength": 3},
         "byte_length": {"type": "integer", "minimum": 0},
         "digest": DIGEST, "content_base64": {"type": "string", "minLength": 1}}
    ))
    manifest = schema("evr-artifact-manifest.v1.schema.json", "Artifact manifest", obj(
        ["manifest_id", "entry_count", "entries", "artifact_root", "manifest_digest"],
        {"manifest_id": {"type": "string", "pattern": "^EVRMAN-[A-Z0-9._-]{3,96}$"},
         "entry_count": {"type": "integer", "minimum": 1},
         "entries": {"type": "array", "minItems": 1,
                     "items": {"$ref": "evr-artifact-entry.v1.schema.json"}},
         "artifact_root": DIGEST, "manifest_digest": DIGEST}
    ))
    subject = schema("evr-review-subject.v1.schema.json", "Review subject", obj(
        ["type", "subject_id", "bindings"],
        {"type": {"enum": ["REPOSITORY", "COMMIT", "RELEASE", "PACKAGE", "ARTIFACT_SET",
                           "STANDARD_CANDIDATE", "WORLD_PACKAGE", "OTHER"]},
         "subject_id": {"type": "string", "minLength": 3},
         "bindings": {"type": "object", "minProperties": 1,
                      "propertyNames": {"enum": ["repository", "commit", "tree", "release",
                                                  "package_digest", "manifest_digest", "artifact_root",
                                                  "standard_id", "world_id", "content_digest"]},
                      "additionalProperties": {"type": "string", "minLength": 1}}}
    ))
    condition = schema("evr-condition-record.v1.schema.json", "Condition", obj(
        ["condition_id", "description", "blocking", "status"],
        {"condition_id": {"type": "string", "minLength": 3}, "description": {"type": "string", "minLength": 1},
         "blocking": {"type": "boolean"}, "status": {"enum": ["OPEN", "SATISFIED", "WAIVED"]}}
    ))
    finding = schema("evr-finding-summary.v1.schema.json", "Finding summary", obj(
        ["finding_id", "severity", "status", "summary"],
        {"finding_id": {"type": "string", "minLength": 3},
         "severity": {"enum": ["BLOCKING", "MAJOR", "MINOR", "INFORMATIONAL"]},
         "status": {"enum": ["OPEN", "RESOLVED", "ACCEPTED_DEBT"]},
         "summary": {"type": "string", "minLength": 1}}
    ))
    verdict = schema("evr-verdict-record.v1.schema.json", "Verdict record", obj(
        ["value", "debt", "conditions", "findings"],
        {"value": {"enum": ["PASS", "PASS_WITH_DEBT", "PASS_WITH_CONDITIONS", "FAIL", "BLOCKED"]},
         "debt": {"type": "array", "items": {"type": "string", "minLength": 1}},
         "conditions": {"type": "array", "items": {"$ref": "evr-condition-record.v1.schema.json"}},
         "findings": {"type": "array", "items": {"$ref": "evr-finding-summary.v1.schema.json"}},
         "blocking_reason": {"type": "string", "minLength": 1}}
    ))
    signature = schema("evr-signature-record.v1.schema.json", "Signature record", obj(
        ["profile", "role", "signer_id", "key_id", "signed_payload_digest", "signature"],
        {"profile": {"type": "string"},
         "role": {"enum": ["REVIEWER", "REVIEW_ORGANIZATION", "RELEASE_AUTHORITY"]},
         "signer_id": {"type": "string", "minLength": 3}, "key_id": {"type": "string", "minLength": 3},
         "signed_payload_digest": DIGEST,
         "signature": {"type": "string", "pattern": "^[A-Za-z0-9+/]{86}==$"}}
    ))
    anchor = schema("evr-anchor-record.v1.schema.json", "Anchor record", obj(
        ["network", "anchor_id", "target_type", "target_digest"],
        {"network": {"type": "string"}, "anchor_id": {"type": "string", "minLength": 3},
         "target_type": {"enum": ["PAYLOAD_DIGEST", "CERTIFICATE_DIGEST", "TRANSPARENCY_LOG_ROOT"]},
         "target_digest": DIGEST}
    ))
    lineage = schema("evr-lineage-record.v1.schema.json", "Lineage record", obj(
        [], {"predecessor_certificate_id": {"type": "string", "pattern": "^EVRCERT-[A-Z0-9._-]{3,96}$"},
             "successor_certificate_id": {"type": "string", "pattern": "^EVRCERT-[A-Z0-9._-]{3,96}$"}}
    ))
    revocation = schema("evr-revocation-record.v1.schema.json", "Revocation record", obj(
        ["revoked_at", "revoking_authority", "reason", "authorized"],
        {"revoked_at": {"type": "string", "format": "date-time"},
         "revoking_authority": {"type": "string", "minLength": 3},
         "reason": {"type": "string", "minLength": 1}, "authorized": {"type": "boolean"},
         "replacement_certificate_id": {"type": "string"}}
    ))
    payload = schema("evr-certificate-payload.v1.schema.json", "Certificate payload", obj(
        ["review", "subject", "verdict", "evidence", "artifact_manifest", "artifact_root",
         "lifecycle", "signature_policy"],
        {"review": obj(["review_id", "protocol", "reviewer_id", "started_at", "completed_at",
                        "methodology", "toolchain", "environment"],
                       {"review_id": {"type": "string", "minLength": 3},
                        "protocol": {"const": "EVR-01"},
                        "reviewer_id": {"type": "string", "minLength": 3},
                        "started_at": {"type": "string", "format": "date-time"},
                        "completed_at": {"type": "string", "format": "date-time"},
                        "methodology": {"type": "string", "minLength": 1},
                        "toolchain": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                        "environment": {"type": "string", "minLength": 1}}),
         "subject": {"$ref": "evr-review-subject.v1.schema.json"},
         "verdict": {"$ref": "evr-verdict-record.v1.schema.json"},
         "evidence": obj(["package_id", "package_digest", "artifact_manifest_digest"],
                         {"package_id": {"type": "string", "minLength": 3},
                          "package_digest": DIGEST, "artifact_manifest_digest": DIGEST}),
         "artifact_manifest": {"$ref": "evr-artifact-manifest.v1.schema.json"},
         "artifact_root": DIGEST,
         "lifecycle": obj(["status", "issued_at"],
                          {"status": {"enum": ["ISSUED", "SUPERSEDED", "REVOKED", "ARCHIVED"]},
                           "issued_at": {"type": "string", "format": "date-time"}}),
         "signature_policy": {"enum": ["REVIEWER_ONLY", "REVIEWER_AND_RELEASE_AUTHORITY"]},
         "lineage": {"$ref": "evr-lineage-record.v1.schema.json"},
         "revocation": {"$ref": "evr-revocation-record.v1.schema.json"}}
    ))
    certificate = schema("evr-review-certificate.v1.schema.json", "EVR-01D review certificate", obj(
        ["standard", "version", "certificate_id", "payload", "payload_canonical", "payload_digest",
         "signatures", "anchors", "extensions"],
        {"standard": {"const": "EVR-01D"}, "version": {"type": "string"},
         "certificate_id": {"type": "string", "pattern": "^EVRCERT-[A-Z0-9._-]{3,96}$"},
         "payload": {"$ref": "evr-certificate-payload.v1.schema.json"},
         "payload_canonical": {"type": "string", "minLength": 2},
         "payload_digest": DIGEST,
         "signatures": {"type": "array", "minItems": 1,
                        "items": {"$ref": "evr-signature-record.v1.schema.json"}},
         "anchors": {"type": "array", "items": {"$ref": "evr-anchor-record.v1.schema.json"}},
         "extensions": {"type": "object", "propertyNames": {"pattern": "^[a-z0-9]+(?:\\.[a-z0-9-]+)+$"},
                        "additionalProperties": obj(["critical", "value"],
                                                    {"critical": {"type": "boolean"}, "value": {}})}}
    ))
    validation = schema("evr-validation-result.v1.schema.json", "Validation result", obj(
        ["standard", "version", "valid", "code", "details", "warnings"],
        {"standard": {"const": "EVR-01D"}, "version": {"const": "1.0.0-rc.1"},
         "valid": {"type": "boolean"},
         "code": {"enum": ["VALID", "INVALID_JSON", "DUPLICATE_JSON_KEY", "INVALID_SCHEMA",
                            "UNSUPPORTED_VERSION", "NON_CANONICAL_PAYLOAD", "INVALID_PAYLOAD_DIGEST",
                            "INVALID_ARTIFACT_MANIFEST", "INVALID_ARTIFACT_ROOT",
                            "MISSING_REQUIRED_SIGNATURE", "INVALID_SIGNATURE",
                            "UNSUPPORTED_SIGNATURE_PROFILE", "INVALID_VERDICT", "INVALID_LINEAGE",
                            "REVOKED", "SUPERSEDED", "UNKNOWN_CRITICAL_EXTENSION",
                            "ANCHOR_UNVERIFIED", "INTERNAL_ERROR"]},
         "details": {"type": "array", "items": {"type": "string"}},
         "warnings": {"type": "array", "items": {"type": "string"}}}
    ))
    authentication = schema("evr-certificate-payload.v1.schema.json", "", {})  # replaced above
    return {item["$id"].rsplit("/", 1)[-1]: item for item in
            [common, entry, manifest, subject, condition, finding, verdict, signature, anchor,
             lineage, revocation, payload, certificate, validation]}


SEEDS = {
    "TEST-REVIEWER-KEY-01": (bytes(range(1, 33)), "reviewer:test-01", "REVIEWER"),
    "TEST-ORG-KEY-01": (bytes(range(33, 65)), "organization:test-01", "REVIEW_ORGANIZATION"),
    "TEST-AUTHORITY-KEY-01": (bytes(range(65, 97)), "authority:test-01", "RELEASE_AUTHORITY"),
    "TEST-WRONG-KEY-01": (bytes(range(97, 129)), "reviewer:wrong", "REVIEWER"),
}


def key_data() -> dict[str, Any]:
    keys = []
    for key_id, (seed, signer, role) in SEEDS.items():
        private = Ed25519PrivateKey.from_private_bytes(seed)
        public = private.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        keys.append({"key_id": key_id, "signer_id": signer, "role": role,
                     "profile": "ED25519-RAW-v1",
                     "public_key": base64.b64encode(public).decode(),
                     "private_seed": base64.b64encode(seed).decode(),
                     "production": False})
    return {"warning": "NON-PRODUCTION TEST KEYS ONLY", "keys": keys}


def artifact_manifest() -> dict[str, Any]:
    values = [("EVRART-REPORT-01", "reports/review.json", "application/json", b'{"result":"PASS"}\n'),
              ("EVRART-TRANSCRIPT-01", "evidence/transcript.txt", "text/plain", b"executed validator\n")]
    entries = [{"artifact_id": aid, "path": path, "media_type": media, "byte_length": len(raw),
                "digest": {"algorithm": "sha256", "value": hashlib.sha256(raw).hexdigest()},
                "content_base64": base64.b64encode(raw).decode()}
               for aid, path, media, raw in values]
    manifest = {"manifest_id": "EVRMAN-REFERENCE-01", "entry_count": len(entries), "entries": entries,
                "artifact_root": {"algorithm": "sha256", "value": "0" * 64}}
    manifest["artifact_root"]["value"] = compute_root(manifest)
    manifest["manifest_digest"] = {"algorithm": "sha256", "value": "0" * 64}
    without = {k: v for k, v in manifest.items() if k != "manifest_digest"}
    manifest["manifest_digest"]["value"] = hashlib.sha256(dumps(without).encode()).hexdigest()
    return manifest


def sign(certificate: dict[str, Any], key_id: str) -> dict[str, Any]:
    seed, signer, role = SEEDS[key_id]
    signature = Ed25519PrivateKey.from_private_bytes(seed).sign(dumps(certificate["payload"]).encode())
    return {"profile": "ED25519-RAW-v1", "role": role, "signer_id": signer, "key_id": key_id,
            "signed_payload_digest": copy.deepcopy(certificate["payload_digest"]),
            "signature": base64.b64encode(signature).decode()}


def certificate(name: str = "PASS", lifecycle: str = "ISSUED", anchors: list[dict[str, Any]] | None = None,
                authority: bool = False, organization: bool = False, extension: bool = False,
                lineage: dict[str, str] | None = None) -> dict[str, Any]:
    manifest = artifact_manifest()
    verdict: dict[str, Any] = {"value": name, "debt": [], "conditions": [], "findings": []}
    if name == "PASS_WITH_DEBT":
        verdict["debt"] = ["Deferred transparency-log publication"]
    elif name == "PASS_WITH_CONDITIONS":
        verdict["conditions"] = [{"condition_id": "COND-01", "description": "Publish key rotation plan",
                                  "blocking": False, "status": "OPEN"}]
    elif name == "FAIL":
        verdict["findings"] = [{"finding_id": "F-01", "severity": "BLOCKING", "status": "OPEN",
                                "summary": "Artifact root did not reproduce in reviewed submission"}]
    elif name == "BLOCKED":
        verdict["blocking_reason"] = "Required hardware evidence was unavailable"
    payload: dict[str, Any] = {
        "review": {"review_id": "EVR-2026-REFERENCE-01", "protocol": "EVR-01",
                   "reviewer_id": "reviewer:test-01", "started_at": "2026-07-26T12:00:00Z",
                   "completed_at": "2026-07-26T13:00:00Z", "methodology": "EVR-01 independent review",
                   "toolchain": ["python:3.11", "jsonschema:4.10.3", "cryptography:41.0.7"],
                   "environment": "linux-x86_64-clean"},
        "subject": {"type": "STANDARD_CANDIDATE", "subject_id": "EVR-01D-REFERENCE",
                    "bindings": {"repository": "https://github.com/EverArcade/example.git",
                                 "commit": "1" * 40, "tree": "2" * 40, "standard_id": "EVR-01D"}},
        "verdict": verdict,
        "evidence": {"package_id": "EVRPKG-REFERENCE-01",
                     "package_digest": {"algorithm": "sha256", "value": "3" * 64},
                     "artifact_manifest_digest": manifest["manifest_digest"]},
        "artifact_manifest": manifest, "artifact_root": manifest["artifact_root"],
        "lifecycle": {"status": lifecycle, "issued_at": "2026-07-26T13:05:00Z"},
        "signature_policy": "REVIEWER_AND_RELEASE_AUTHORITY" if authority else "REVIEWER_ONLY",
    }
    if lineage:
        payload["lineage"] = lineage
    if lifecycle == "REVOKED":
        payload["revocation"] = {"revoked_at": "2026-07-27T13:05:00Z",
                                 "revoking_authority": "authority:test-01",
                                 "reason": "Test revocation", "authorized": True}
    cert = {"standard": "EVR-01D", "version": "1.0.0-rc.1",
            "certificate_id": f"EVRCERT-{lifecycle}-{name}".replace("_", "-"),
            "payload": payload, "payload_canonical": dumps(payload), "payload_digest": digest_payload(payload),
            "signatures": [], "anchors": anchors or [], "extensions": {}}
    cert["signatures"].append(sign(cert, "TEST-REVIEWER-KEY-01"))
    if organization:
        cert["signatures"].append(sign(cert, "TEST-ORG-KEY-01"))
    if authority:
        cert["signatures"].append(sign(cert, "TEST-AUTHORITY-KEY-01"))
    if extension:
        cert["extensions"]["org.everarcade.evr.note"] = {"critical": False, "value": {"note": "example"}}
    return cert


def finalize(cert: dict[str, Any], resign: bool = True) -> dict[str, Any]:
    cert["payload_canonical"] = dumps(cert["payload"])
    cert["payload_digest"] = digest_payload(cert["payload"])
    if resign:
        keys = [record["key_id"] for record in cert.get("signatures", [])]
        cert["signatures"] = [sign(cert, key) for key in keys if key in SEEDS]
    return cert


def generate() -> None:
    for name, value in schemas().items():
        write_json(ROOT / "schema" / name, value)
    write_json(ROOT / "fixtures" / "test-keys.json", key_data())
    base = certificate()
    valid: dict[str, dict[str, Any]] = {
        "pass": base,
        "pass-with-debt": certificate("PASS_WITH_DEBT"),
        "pass-with-conditions": certificate("PASS_WITH_CONDITIONS"),
        "pass-with-blocking-condition": certificate("PASS_WITH_CONDITIONS"),
        "fail": certificate("FAIL"),
        "blocked": certificate("BLOCKED"),
        "superseded": certificate("PASS", "SUPERSEDED", lineage={"successor_certificate_id": "EVRCERT-NEXT-01"}),
        "revoked": certificate("PASS", "REVOKED"),
        "multisignature": certificate(organization=True),
        "authority-signed": certificate(authority=True),
        "extensions": certificate(extension=True),
        "prior-lineage": certificate(lineage={"predecessor_certificate_id": "EVRCERT-PRIOR-01"}),
        "complete-stack": certificate(authority=True, organization=True),
    }
    valid["pass-with-blocking-condition"]["payload"]["verdict"]["conditions"][0]["blocking"] = True
    finalize(valid["pass-with-blocking-condition"])
    for network in ("XRPL", "XAHAU"):
        item = certificate()
        item["anchors"] = [{"network": network, "anchor_id": f"{network.lower()}-test-0001",
                            "target_type": "PAYLOAD_DIGEST", "target_digest": item["payload_digest"]}]
        valid[network.lower() + "-anchored"] = item
    destinations = {
        "pass": "pass", "pass-with-debt": "pass-with-debt",
        "pass-with-conditions": "pass-with-conditions",
        "pass-with-blocking-condition": "pass-with-conditions", "fail": "fail", "blocked": "blocked",
        "superseded": "superseded", "revoked": "revoked", "multisignature": "multisignature",
        "authority-signed": "authority-signed", "xrpl-anchored": "xrpl-anchored",
        "xahau-anchored": "xahau-anchored", "extensions": "extensions",
        "prior-lineage": "lineage", "complete-stack": "complete-stack",
    }
    expected: dict[str, str] = {}
    for name, value in valid.items():
        write_json(ROOT / "fixtures" / "valid" / f"{name}.json", value)
        write_json(ROOT / "examples" / destinations[name] / f"{name}.certificate.json", value)
        expected[f"valid/{name}.json"] = "REVOKED" if name == "revoked" else (
            "SUPERSEDED" if name == "superseded" else "VALID")

    invalid: dict[str, tuple[bytes | dict[str, Any], str]] = {}
    def mutate(name: str, code: str, fn: Any, source: dict[str, Any] | None = None,
               resign: bool = False) -> None:
        item = copy.deepcopy(source or base)
        fn(item)
        if resign:
            finalize(item)
        invalid[name] = (item, code)

    invalid["duplicate-top-level-key"] = (
        b'{"standard":"EVR-01D","standard":"EVR-01D"}', "DUPLICATE_JSON_KEY")
    invalid["duplicate-nested-key"] = (
        b'{"standard":"EVR-01D","version":"1.0.0-rc.1","payload":{"x":1,"x":2}}',
        "DUPLICATE_JSON_KEY")
    invalid["malformed-utf8"] = (b'{"standard":"\xff"}', "INVALID_JSON")
    invalid["forbidden-number"] = (b'{"version":1.2}', "NON_CANONICAL_PAYLOAD")
    mutate("noncanonical-payload", "NON_CANONICAL_PAYLOAD",
           lambda c: c.__setitem__("payload_canonical", "{ }"))
    mutate("unsupported-version", "UNSUPPORTED_VERSION", lambda c: c.__setitem__("version", "2.0.0"))
    mutate("missing-certificate-id", "INVALID_SCHEMA", lambda c: c.pop("certificate_id"))
    mutate("malformed-certificate-id", "INVALID_SCHEMA", lambda c: c.__setitem__("certificate_id", "bad"))
    mutate("subject-type-mismatch", "INVALID_SCHEMA",
           lambda c: c["payload"]["subject"].__setitem__("bindings", {"repository": "x"}), resign=True)
    mutate("commit-mismatch", "INVALID_SIGNATURE",
           lambda c: (c["payload"]["subject"]["bindings"].__setitem__("commit", "9" * 40),
                      finalize(c, resign=False)))
    mutate("package-identity-mismatch", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["evidence"].__setitem__("artifact_manifest_digest",
                                                           {"algorithm": "sha256", "value": "9" * 64}), resign=True)
    mutate("certificate-replay", "INVALID_SIGNATURE",
           lambda c: (c["payload"]["subject"].__setitem__("subject_id", "OTHER-SUBJECT"),
                      finalize(c, resign=False)))
    mutate("wrong-payload-digest", "INVALID_PAYLOAD_DIGEST",
           lambda c: c["payload_digest"].__setitem__("value", "9" * 64))
    mutate("wrong-artifact-root", "INVALID_ARTIFACT_ROOT",
           lambda c: c["payload"]["artifact_manifest"]["artifact_root"].__setitem__("value", "9" * 64), resign=True)
    mutate("missing-artifact", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"]["entries"].pop(), resign=True)
    mutate("extra-artifact", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"]["entries"].append(
               copy.deepcopy(c["payload"]["artifact_manifest"]["entries"][0])), resign=True)
    mutate("duplicate-path", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"]["entries"][1].__setitem__(
               "path", c["payload"]["artifact_manifest"]["entries"][0]["path"]), resign=True)
    mutate("path-collision", "INVALID_SCHEMA",
           lambda c: c["payload"]["artifact_manifest"]["entries"][1].__setitem__("path", "a/../reports/review.json"), resign=True)
    mutate("duplicate-artifact-entry", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"]["entries"][1].__setitem__(
               "artifact_id", c["payload"]["artifact_manifest"]["entries"][0]["artifact_id"]), resign=True)
    mutate("wrong-byte-length", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"]["entries"][0].__setitem__("byte_length", 999), resign=True)
    mutate("wrong-media-type", "INVALID_SCHEMA",
           lambda c: c["payload"]["artifact_manifest"]["entries"][0].__setitem__("media_type", ""), resign=True)
    mutate("supplied-total", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"].__setitem__("entry_count", 99), resign=True)
    mutate("truncated-manifest", "INVALID_ARTIFACT_MANIFEST",
           lambda c: c["payload"]["artifact_manifest"]["entries"].pop(), resign=True)
    mutate("unknown-verdict", "INVALID_SCHEMA", lambda c: c["payload"]["verdict"].__setitem__("value", "MAYBE"), resign=True)
    pass_block = certificate()
    pass_block["payload"]["verdict"]["conditions"] = [{"condition_id": "C-1", "description": "open",
                                                        "blocking": True, "status": "OPEN"}]
    finalize(pass_block)
    invalid["pass-open-blocker"] = (pass_block, "INVALID_VERDICT")
    mutate("debt-without-debt", "INVALID_VERDICT",
           lambda c: c["payload"]["verdict"].__setitem__("value", "PASS_WITH_DEBT"), resign=True)
    mutate("conditions-without-conditions", "INVALID_VERDICT",
           lambda c: c["payload"]["verdict"].__setitem__("value", "PASS_WITH_CONDITIONS"), resign=True)
    mutate("fail-without-finding", "INVALID_VERDICT",
           lambda c: c["payload"]["verdict"].__setitem__("value", "FAIL"), resign=True)
    mutate("blocked-without-reason", "INVALID_VERDICT",
           lambda c: c["payload"]["verdict"].__setitem__("value", "BLOCKED"), resign=True)
    contradictory = certificate("PASS_WITH_DEBT")
    contradictory["payload"]["verdict"]["conditions"] = [{"condition_id": "C-1", "description": "x",
                                                           "blocking": True, "status": "OPEN"}]
    finalize(contradictory)
    invalid["contradictory-verdict"] = (contradictory, "INVALID_VERDICT")
    mutate("missing-reviewer-signature", "INVALID_SCHEMA", lambda c: c.__setitem__("signatures", []))
    mutate("corrupted-signature", "INVALID_SIGNATURE",
           lambda c: c["signatures"][0].__setitem__("signature", base64.b64encode(b"0" * 64).decode()))
    mutate("wrong-reviewer-key", "INVALID_SIGNATURE",
           lambda c: c["signatures"][0].__setitem__("key_id", "TEST-WRONG-KEY-01"))
    mutate("signature-noncanonical", "INVALID_SIGNATURE",
           lambda c: c["signatures"][0].__setitem__("signature", sign(c, "TEST-WRONG-KEY-01")["signature"]))
    mutate("signature-wrong-payload", "INVALID_SIGNATURE",
           lambda c: c["signatures"][0]["signed_payload_digest"].__setitem__("value", "8" * 64))
    mutate("signature-role-mismatch", "INVALID_SIGNATURE",
           lambda c: c["signatures"][0].__setitem__("role", "RELEASE_AUTHORITY"))
    mutate("unsupported-signature", "UNSUPPORTED_SIGNATURE_PROFILE",
           lambda c: c["signatures"][0].__setitem__("profile", "MINISIGN-v1"))
    mutate("minisign-not-consumable", "UNSUPPORTED_SIGNATURE_PROFILE",
           lambda c: c["signatures"][0].__setitem__("profile", "MINISIGN"))
    authority_missing = certificate(authority=True)
    authority_missing["signatures"] = authority_missing["signatures"][:1]
    invalid["missing-authority-signature"] = (authority_missing, "MISSING_REQUIRED_SIGNATURE")
    multi_invalid = certificate(authority=True)
    multi_invalid["signatures"][1]["signature"] = base64.b64encode(b"1" * 64).decode()
    invalid["invalid-multisignature"] = (multi_invalid, "INVALID_SIGNATURE")
    mutate("revoked-without-record", "INVALID_LINEAGE",
           lambda c: c["payload"]["lifecycle"].__setitem__("status", "REVOKED"), resign=True)
    mutate("revocation-on-active", "INVALID_LINEAGE",
           lambda c: c["payload"].__setitem__("revocation", certificate("PASS", "REVOKED")["payload"]["revocation"]), resign=True)
    revoked_unauthorized = certificate("PASS", "REVOKED")
    revoked_unauthorized["payload"]["revocation"]["authorized"] = False
    finalize(revoked_unauthorized)
    invalid["unauthorized-revocation"] = (revoked_unauthorized, "INVALID_LINEAGE")
    mutate("superseded-no-successor", "INVALID_LINEAGE",
           lambda c: c["payload"]["lifecycle"].__setitem__("status", "SUPERSEDED"), resign=True)
    mutate("successor-on-active", "INVALID_LINEAGE",
           lambda c: c["payload"].__setitem__("lineage", {"successor_certificate_id": "EVRCERT-NEXT"}), resign=True)
    mutate("contradictory-lineage", "INVALID_LINEAGE",
           lambda c: (c["payload"].__setitem__("lineage", {"successor_certificate_id": "EVRCERT-NEXT"}),
                      c["payload"]["lifecycle"].__setitem__("status", "ARCHIVED")), resign=True)
    revoked_early = certificate("PASS", "REVOKED")
    revoked_early["payload"]["revocation"]["revoked_at"] = "2020-01-01T00:00:00Z"
    finalize(revoked_early)
    invalid["successor-before-predecessor"] = (revoked_early, "INVALID_LINEAGE")
    mutate("revoked-treated-active", "INVALID_LINEAGE",
           lambda c: c["payload"].__setitem__("revocation", certificate("PASS", "REVOKED")["payload"]["revocation"]), resign=True)
    mutate("unknown-critical-extension", "UNKNOWN_CRITICAL_EXTENSION",
           lambda c: c["extensions"].__setitem__("org.example.unknown", {"critical": True, "value": {}}))
    malformed_anchor = certificate()
    malformed_anchor["anchors"] = [{"network": "XRPL"}]
    invalid["malformed-anchor"] = (malformed_anchor, "INVALID_SCHEMA")
    mutate("anchor-wrong-digest", "ANCHOR_UNVERIFIED",
           lambda c: c["anchors"].append({"network": "XRPL", "anchor_id": "bad-anchor",
                                           "target_type": "PAYLOAD_DIGEST",
                                           "target_digest": {"algorithm": "sha256", "value": "9" * 64}}))
    mutate("unsupported-network", "ANCHOR_UNVERIFIED",
           lambda c: c["anchors"].append({"network": "BITCOIN", "anchor_id": "bad-anchor",
                                           "target_type": "PAYLOAD_DIGEST",
                                           "target_digest": c["payload_digest"]}))
    mutate("anchor-as-signature", "INVALID_SCHEMA",
           lambda c: (c.__setitem__("signatures", []),
                      c["anchors"].append({"network": "XRPL", "anchor_id": "bad-anchor",
                                           "target_type": "PAYLOAD_DIGEST",
                                           "target_digest": c["payload_digest"]})))

    for name, (value, code) in invalid.items():
        path = ROOT / "fixtures" / "invalid" / f"{name}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(value, bytes):
            path.write_bytes(value)
        else:
            write_json(path, value)
        expected[f"invalid/{name}.json"] = code
    index = {"schema_version": "evr-01d.fixture-index.v1",
             "fixtures": [{"path": path, "kind": path.split("/", 1)[0], "expected": code}
                          for path, code in sorted(expected.items())]}
    write_json(ROOT / "conformance" / "fixture-index.json", index)
    write_json(ROOT / "conformance" / "expected-results.json",
               {"computed_from": "fixture-index.json", "results": expected})


if __name__ == "__main__":
    generate()
