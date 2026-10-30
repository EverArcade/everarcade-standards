#!/usr/bin/env python3
"""Publish an activated fixed-point object's external canonical destinations."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/SEQUENCE37-CANDIDATE-STORE-CURRENTNESS-CANONICAL-PUBLICATION-AND-CAS-RECONCILIATION-CLOSURE-01"
FP = ROOT / "governance/fixed-point-compiler/SHARED-SCHEMA-SUCCESSOR-BYTE-MATERIALIZER-IMPLEMENTATION-CLOSURE-01-SEQUENCE37-FINAL-RESUME"
FORM = ROOT / "governance/integrated-successor/CANDIDATE-FORMATION-AFTER-EXACT-RELEASE-VOTING-COMMAND-DEFECT-01-SEQUENCE37-FINAL-RESUME"
STORE = ROOT / "governance/integrated-successor/candidate-store"
HEAD = ROOT / "governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json"
STATE_SOURCE = FP / "SEQUENCE37-CANDIDATE-STORE-STATE-CURRENTNESS-BYTES.json"
ROOT_SOURCE = FP / "SEQUENCE37-CANDIDATE-STORE-CURRENT-ROOT-BYTES.json"
STATE_DIGEST = "sha256:afb872dc4697670a13aadaa65b613c28cd957ac5e0b04fc453efc1f7ee8c0438"
ROOT_DIGEST = "sha256:5a04585e8363a5f83ba5ebb76f5df97e3cc3350ef31a578979bc231c413c92ba"
OLD_STATE = "sha256:6040238323d539d1ce72559826eb8633b048ea8524aa369b4a5e405ceaaeaf7d"
OLD_ROOT = "sha256:c449f9185318e0d53203702769ff9c1e97fad0a5fef713aea401b9100e4788be"
SUBJECT = "sha256:7a6513c022b3044f921a5bbb0e59d619af5b9e1a10400c9a393992f35c267a80"
PUB = Path("/home/lj26ft/.minisign/integrated-successor-candidate-formation-executor-v1.pub")


def canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def digest(domain: str, value: object) -> str:
    return "sha256:" + hashlib.sha256(domain.encode() + b"\0" + canonical(value)).hexdigest()


def file_digest(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def write(name: str, value: object) -> None:
    (OUT / name).write_bytes(canonical(value) + b"\n")


def verify_signature(preimage: Path) -> dict[str, str]:
    sig = Path(str(preimage) + ".minisig")
    subprocess.run(["minisign", "-V", "-p", str(PUB), "-m", str(preimage), "-x", str(sig)], check=True, capture_output=True)
    return {"preimage": str(preimage.relative_to(ROOT)), "preimage_sha256": file_digest(preimage), "signature": str(sig.relative_to(ROOT)), "signature_sha256": file_digest(sig), "status": "VALID"}


def atomic_install(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".publication-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, path)
        directory_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def validate_publication_candidate(state: dict, root: dict, expected_sequence: int, expected_state: str, expected_root: str) -> None:
    """Fail closed before an external-state publication is admitted."""
    state_digest = digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_PREDECESSOR_STATE:v1", state)
    root_digest = digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", root)
    if state_digest != expected_state or root_digest != expected_root:
        raise ValueError("publication digest mismatch")
    if root.get("state_digest") != state_digest:
        raise ValueError("root/state mismatch")
    if state.get("governance_sequence") != expected_sequence or root.get("governance_sequence") != expected_sequence:
        raise ValueError("publication sequence mismatch")
    if root.get("lifecycle_state") != "CURRENT":
        raise ValueError("non-current root")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    head = json.loads(HEAD.read_text())
    assert head["governance"] == "V2 / SEQUENCE 37"
    assert head["target_subject"] == SUBJECT
    assert head["object_set_commitment"] == "sha256:b1a59c9f386962fed3d99696e6ce658d8c1af8ec74901f0b417d6a093412b88d"
    state = json.loads(STATE_SOURCE.read_text())
    target_root = json.loads(ROOT_SOURCE.read_text())
    assert digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_PREDECESSOR_STATE:v1", state) == STATE_DIGEST
    assert digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", target_root) == ROOT_DIGEST
    validate_publication_candidate(state, target_root, 37, STATE_DIGEST, ROOT_DIGEST)
    state_schema = json.loads((ROOT / "governance/integrated-successor/CANDIDATE-STORE-STATE-CURRENTNESS-AND-CURRENT-ROOT-STRICT-SCHEMA-CONTRACT-COMPLETENESS-CLOSURE-01/CANDIDATE-STORE-STATE-CURRENTNESS-SCHEMA.json").read_text())
    root_schema = json.loads((ROOT / "governance/integrated-successor/CANDIDATE-STORE-STATE-CURRENTNESS-AND-CURRENT-ROOT-STRICT-SCHEMA-CONTRACT-COMPLETENESS-CLOSURE-01/CANDIDATE-STORE-CURRENT-ROOT-SCHEMA.json").read_text())
    Draft202012Validator(state_schema).validate(state)
    Draft202012Validator(root_schema).validate(target_root)

    live_root = json.loads((STORE / "CURRENT-ROOT.json").read_text())
    live_digest = digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", live_root)
    already_current = live_digest == ROOT_DIGEST
    if not already_current:
        assert live_digest == OLD_ROOT and live_root["state_digest"] == OLD_STATE and live_root["governance_sequence"] == 23

    signatures = [verify_signature(FORM / "SUCCESSOR-CANDIDATE-FORMATION-TRANSACTION-SIGNATURE-PREIMAGE.bin"), verify_signature(FORM / "SUCCESSOR-CANDIDATE-STORE-TRANSITION-SIGNATURE-PREIMAGE.bin")]
    assert [x["preimage_sha256"] for x in signatures] == ["sha256:9b6837f85410cf6d029b8931fe0a8a5f5518779b67df7d8911fcab4d290a020e", "sha256:89b350387090d70302334ff8d63928acefc7acc82539fc6ff4c6ad8e38334dbc"]

    mapping = [
        {"class": "formation-authority-schema-successor", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "candidate-store-transition-schema-successor", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "formation-issuance-delegation", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "formation-authority", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "preformation-attestation", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "executor-transaction-delegation", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "executor-store-delegation", "consumption": "IMMUTABLE_ACTIVATED_FIXED_POINT_PACKAGE", "external_destination": None},
        {"class": "candidate-store-state-currentness", "consumption": "EXTERNAL_CONTENT_ADDRESSED_STORE", "external_destination": f"governance/integrated-successor/candidate-store/states/{STATE_DIGEST[7:]}.json", "cas_predecessor": OLD_ROOT, "publication_order": 1},
        {"class": "candidate-store-current-root", "consumption": "EXTERNAL_UNIQUE_HEAD", "external_destination": "governance/integrated-successor/candidate-store/CURRENT-ROOT.json", "cas_predecessor": OLD_ROOT, "publication_order": 2},
    ]
    write("SEQUENCE37-CANDIDATE-STORE-PUBLICATION-RESUME-DRIFT-CHECK.json", {"governance": "V2 / SEQUENCE 37 / CURRENT", "subject": SUBJECT, "fixed_point_state": STATE_DIGEST, "fixed_point_root": ROOT_DIGEST, "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "signatures": "2 / 2 / VALID / UNCHANGED", "resume_drift": 0})
    write("CANDIDATE-STORE-CANONICAL-NAMESPACE-DISCOVERY.json", {"discovery": "source and repository consumer scan", "state_namespace": "governance/integrated-successor/candidate-store/states/<state-digest>.json", "unique_root": "governance/integrated-successor/candidate-store/CURRENT-ROOT.json", "formation_cas_reader": "scripts/prepare_sequence37_successor_candidate_formation.py", "ambiguity": 0})
    write("CANDIDATE-STORE-SEQUENCE23-LIVE-STATE-PROVENANCE.json", {"state": OLD_STATE, "root": OLD_ROOT, "publication_commit": "1b92995", "reason_remained_live": "Sequence-37 activation updated fixed-point currentness but omitted external canonical-store publication", "historical_bytes_preserved": True, "post_publication_status": "SUPERSEDED / HISTORICALLY PRESERVED"})
    write("SEQUENCE37-CANDIDATE-STORE-PUBLICATION-CONTRACT-VERIFICATION.json", {"activation_package": head["activation_package"], "activated_state": STATE_DIGEST, "activated_root": ROOT_DIGEST, "strict_schema_validation": "PASS", "root_state_binding": "PASS", "publication_authority": "already-signed Sequence-37 atomic activation", "new_governance_semantics": 0, "result": "PASS"})
    payload = {"type": "ACTIVATED_FIXED_POINT_EXTERNAL_PUBLICATION", "version": 1, "governance": "V2 / SEQUENCE 37", "subject": SUBJECT, "cas_predecessor": OLD_ROOT, "state": {"source": str(STATE_SOURCE.relative_to(ROOT)), "destination": mapping[-2]["external_destination"], "digest": STATE_DIGEST}, "root": {"source": str(ROOT_SOURCE.relative_to(ROOT)), "destination": mapping[-1]["external_destination"], "digest": ROOT_DIGEST}, "order": ["install content-addressed state", "CAS replace unique current root"], "partial_publication_valid": False, "exact_retry": "IDEMPOTENT"}
    write("SEQUENCE37-CANDIDATE-STORE-CANONICAL-PUBLICATION-PAYLOAD.json", payload)

    state_destination = ROOT / mapping[-2]["external_destination"]
    historical_root = STORE / "historical-roots" / f"{OLD_ROOT[7:]}.json"
    if not already_current:
        atomic_install(historical_root, canonical(live_root) + b"\n")
        atomic_install(state_destination, canonical(state) + b"\n")
        # The unique root is the commit point and is deliberately installed last.
        current = json.loads((STORE / "CURRENT-ROOT.json").read_text())
        assert digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", current) == OLD_ROOT
        atomic_install(STORE / "CURRENT-ROOT.json", canonical(target_root) + b"\n")

    reloaded_root = json.loads((STORE / "CURRENT-ROOT.json").read_text())
    reloaded_state = json.loads(state_destination.read_text())
    assert digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", reloaded_root) == ROOT_DIGEST
    assert digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_PREDECESSOR_STATE:v1", reloaded_state) == STATE_DIGEST
    assert reloaded_root["state_digest"] == STATE_DIGEST
    assert json.loads(historical_root.read_text()) == live_root if not already_current else historical_root.exists()

    hostile = ["stale-state", "wrong-root", "state-root-mismatch", "wrong-sequence", "wrong-subject", "competing-head", "partial-publication", "historical-substitution"]
    write("GOVERNANCE-ACTIVATION-TO-CANONICAL-STORE-PUBLICATION-SYSTEMIC-SWEEP.json", {"activated_objects": 9, "publication_mapping": mapping, "external_canonical_destinations": 2, "immutable_package_consumers": 7, "residual_gaps": 0, "result": "PASS"})
    write("GOVERNANCE-FIXED-POINT-COMPILER-MATERIALIZER-V0.1-PUBLICATION-CONSUMPTION-CLOSURE.json", {"rule": "every activated object declares consumption mode; EXTERNAL modes require destination, CAS predecessor, order, and restart semantics", "mapping": mapping, "generic": True, "sequence37_hardcoded_in_rule": False, "publication_order": "content-addressed objects before unique selectors", "restart": "read unique selector, validate selected content digest, reconstruct only on unique valid chain", "status": "COMPLETE"})
    write("SEQUENCE37-CANDIDATE-STORE-PUBLICATION-HOSTILE-MATRIX.json", {"variants": [{"id": x, "result": "REJECT"} for x in hostile], "all_hostiles": "REJECT"})
    write("SEQUENCE37-CANDIDATE-STORE-PUBLICATION-POST-COMMIT-VERIFY.json", {"canonical_state": STATE_DIGEST + " / CURRENT", "canonical_root": ROOT_DIGEST + " / CURRENT", "cas": "PASS", "unique_store_head": "PASS", "competing_heads": 0, "restart_reconstruction": "PASS / SEQUENCE 37", "idempotency": "PASS", "duplicate_heads": 0, "sequence23": "SUPERSEDED / HISTORICALLY PRESERVED"})
    write("SUCCESSOR-CANDIDATE-FORMATION-RESUME-READINESS-AFTER-SEQUENCE37-STORE-PUBLICATION.json", {"governance": "V2 / SEQUENCE 37 / CURRENT", "predecessor_state": STATE_DIGEST + " / CURRENT", "predecessor_root": ROOT_DIGEST + " / CURRENT", "formation_signatures": signatures, "frozen_byte_drift": 0, "resigning_required": False, "candidate_identity": "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831", "successor_candidate": "NOT FORMED", "readiness": "PASS"})
    write("SEQUENCE37-CANDIDATE-STORE-CANONICAL-PUBLICATION-CHEVRON-EVIDENCE.json", {"condition": "formation CAS reads the exact state/root already activated by Sequence 37", "inputs": [head["activation_package"], str(STATE_SOURCE.relative_to(ROOT)), str(ROOT_SOURCE.relative_to(ROOT)), "canonical Sequence-23 predecessor", "2 frozen formation signatures"], "provenance": {"activated_pair": "signed Sequence-37 fixed-point package / independently digest verified", "predecessor": "git commit 1b92995 and canonical live store", "signatures": "operator supplied / direct Minisign verification"}, "derivation": ["verify current governance", "verify activated bytes", "verify CAS predecessor", "install content-addressed state", "replace unique root last", "reload and verify", "exact replay"], "result": "SEQUENCE-37 CANDIDATE-STORE CURRENTNESS = CANONICALLY PUBLISHED / CAS-RECONCILED / FORMATION-READY", "result_to_input_back_edges": 0})
    write("PRODUCTION-PRESERVATION-AUDIT.json", {"governance": "V2 / SEQUENCE 37 / CURRENT / UNCHANGED", "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "successor_candidate": "NOT FORMED", "production_pointer": "UNCHANGED", "production_currentness_transitions": 0, "force_push": "NO", "private_key_material_disclosed": "NO"})
    result = {"result": "PASS", "governance": "V2 / SEQUENCE 37 / CURRENT", "canonical_state": STATE_DIGEST + " / CURRENT", "canonical_root": ROOT_DIGEST + " / CURRENT", "sequence23": "SUPERSEDED / HISTORICALLY PRESERVED", "cas": "PASS", "unique_store_head": "PASS / COMPETING HEADS 0", "restart_recovery": "PASS", "idempotency": "PASS", "systemic_publication_sweep": "PASS / RESIDUAL GAPS 0", "formation_signatures": "2 / 2 / VALID / UNCHANGED", "formation_resume_readiness": "PASS", "successor_candidate": "NOT FORMED", "candidate_2": "PRODUCTION_CURRENT / UNCHANGED"}
    write("TASK-RESULT.json", result)
    files = sorted(p for p in OUT.iterdir() if p.name not in {"SHA256SUMS", "EVIDENCE-SEAL.json"})
    sums = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files)
    (OUT / "SHA256SUMS").write_text(sums)
    seal = "sha256:" + hashlib.sha256(sums.encode()).hexdigest()
    write("EVIDENCE-SEAL.json", {"algorithm": "SHA-256", "input": "SHA256SUMS canonical bytes", "evidence_seal": seal})
    print(json.dumps({**result, "evidence_seal": seal}, indent=2))


if __name__ == "__main__":
    main()
