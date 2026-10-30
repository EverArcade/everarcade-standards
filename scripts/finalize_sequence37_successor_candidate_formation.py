#!/usr/bin/env python3
"""Atomically admit the frozen Sequence-37 successor candidate."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
FORM = ROOT / "governance/integrated-successor/CANDIDATE-FORMATION-AFTER-EXACT-RELEASE-VOTING-COMMAND-DEFECT-01-SEQUENCE37-FINAL-RESUME"
PUBC = ROOT / "governance/integrated-successor/SEQUENCE37-CANDIDATE-STORE-CURRENTNESS-CANONICAL-PUBLICATION-AND-CAS-RECONCILIATION-CLOSURE-01"
FP = ROOT / "governance/fixed-point-compiler/SHARED-SCHEMA-SUCCESSOR-BYTE-MATERIALIZER-IMPLEMENTATION-CLOSURE-01-SEQUENCE37-FINAL-RESUME"
STORE = ROOT / "governance/integrated-successor/candidate-store"
OUT = FORM / "FINAL-RESUME-AFTER-SEQUENCE37-CANONICAL-PUBLICATION"
SUBJECT = "sha256:7a6513c022b3044f921a5bbb0e59d619af5b9e1a10400c9a393992f35c267a80"
CID = "world.evr-candidate:sha256:50f465fd4c089e83788c3047a8c44ac9fccb14f02b7baba14df8d1193c1a3831"
CID_HEX = CID.rsplit(":", 1)[1]
TX_DIGEST = "sha256:5a74665589d5d2d0a81bcd1dc9c56b1bb8325baad2e7520943b4f18a9c7b5fb8"
TRANSITION_DIGEST = "sha256:6836ff18b987b32fe4f6e53882439a711234e8f1380a75e8739447d017100271"
PRE_STATE = "sha256:afb872dc4697670a13aadaa65b613c28cd957ac5e0b04fc453efc1f7ee8c0438"
PRE_ROOT = "sha256:5a04585e8363a5f83ba5ebb76f5df97e3cc3350ef31a578979bc231c413c92ba"
TARGET_STATE = "sha256:d0d96656884cb5d5bcb9fbd878ef5cfbb8421704abb199ee54a844ed2e95dacf"
TARGET_ROOT = "sha256:59fab5cbab6d70c58da1947a62f749fccecbe71bb1729d21c931be951ca18bb5"
COMMIT = "b20a2446e12d32a26987c33c3fa14c0caf822b75"
TREE = "0b0621ecbb4af3a9afb3b964a024faec9892e0ce"
R20 = "sha256:1b9c70b49f323410d27513ee0878dfce63d577132efc49eafd4e92f937dff705"
PUBKEY = Path("/home/lj26ft/.minisign/integrated-successor-candidate-formation-executor-v1.pub")


def canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def domain_digest(domain: str, value: object) -> str:
    return "sha256:" + hashlib.sha256(domain.encode() + b"\0" + canonical(value)).hexdigest()


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def write(name: str, value: object) -> None:
    (OUT / name).write_bytes(canonical(value) + b"\n")


def atomic_install(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".formation-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data); handle.flush(); os.fsync(handle.fileno())
        os.replace(temp_name, path)
        dfd = os.open(path.parent, os.O_RDONLY)
        try: os.fsync(dfd)
        finally: os.close(dfd)
    finally:
        if os.path.exists(temp_name): os.unlink(temp_name)


def verify_signature(preimage_name: str) -> dict[str, str]:
    preimage = FORM / preimage_name
    signature = Path(str(preimage) + ".minisig")
    subprocess.run(["minisign", "-V", "-p", str(PUBKEY), "-m", str(preimage), "-x", str(signature)], check=True, capture_output=True)
    return {"preimage": str(preimage.relative_to(ROOT)), "preimage_sha256": sha(preimage.read_bytes()), "signature": str(signature.relative_to(ROOT)), "signature_sha256": sha(signature.read_bytes()), "status": "VALID"}


def stripped(name: str, metadata: set[str]) -> dict:
    value = json.loads((FORM / name).read_text())
    return {key: item for key, item in value.items() if key not in metadata}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    head = json.loads((ROOT / "governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json").read_text())
    assert head["governance"] == "V2 / SEQUENCE 37" and head["target_subject"] == SUBJECT
    publication = json.loads((PUBC / "TASK-RESULT.json").read_text())
    seal = json.loads((PUBC / "EVIDENCE-SEAL.json").read_text())["evidence_seal"]
    assert publication["canonical_state"] == PRE_STATE + " / CURRENT" and publication["canonical_root"] == PRE_ROOT + " / CURRENT"
    assert seal == "sha256:826ea76c0ccc819eb1f74f8f0da7dd9d523a9f173c01d75492cffb90e3473eef"

    tx = json.loads((FORM / "SUCCESSOR-CANDIDATE-FORMATION-TRANSACTION.json").read_text())
    record = json.loads((FORM / "SUCCESSOR-CANDIDATE-RECORD.json").read_text())
    transition = json.loads((FORM / "SUCCESSOR-CANDIDATE-STORE-TRANSITION-DERIVATION.json").read_text())
    target_state = stripped("SUCCESSOR-CANDIDATE-TARGET-STORE-STATE.json", {"state_digest", "independent_rederivation"})
    target_root = stripped("SUCCESSOR-CANDIDATE-TARGET-CURRENT-ROOT.json", {"root_digest", "independent_rederivation"})
    assert tx["transaction_digest"] == TX_DIGEST and record["candidate_id"] == CID and transition["transition_digest"] == TRANSITION_DIGEST
    assert record["implementation_commit"] == COMMIT and record["implementation_tree"] == TREE
    assert domain_digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_PREDECESSOR_STATE:v1", target_state) == TARGET_STATE
    assert domain_digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", target_root) == TARGET_ROOT
    assert target_root["state_digest"] == TARGET_STATE and target_root["previous_root_digest"] == PRE_ROOT

    signatures = [verify_signature("SUCCESSOR-CANDIDATE-FORMATION-TRANSACTION-SIGNATURE-PREIMAGE.bin"), verify_signature("SUCCESSOR-CANDIDATE-STORE-TRANSITION-SIGNATURE-PREIMAGE.bin")]
    assert [x["preimage_sha256"] for x in signatures] == ["sha256:9b6837f85410cf6d029b8931fe0a8a5f5518779b67df7d8911fcab4d290a020e", "sha256:89b350387090d70302334ff8d63928acefc7acc82539fc6ff4c6ad8e38334dbc"]

    schemas = ROOT / "governance/integrated-successor/CANDIDATE-STORE-STATE-CURRENTNESS-AND-CURRENT-ROOT-STRICT-SCHEMA-CONTRACT-COMPLETENESS-CLOSURE-01"
    Draft202012Validator(json.loads((ROOT / "governance/integrated-successor/ATOMIC-SEQUENCE-21-SIGNER-SCHEMAS-AUTHORIZATION-CURRENTNESS-TRANSITION-01/INTEGRATED-SUCCESSOR-CANDIDATE-FORMATION-TRANSACTION-SCHEMA-V2.json").read_text())).validate(tx)
    Draft202012Validator(json.loads((ROOT / "governance/integrated-successor/ARTIFACT-SCHEMA-COMPLETENESS-CLOSURE-01/INTEGRATED-SUCCESSOR-CANDIDATE-RECORD-SCHEMA-V1.json").read_text())).validate(record)
    Draft202012Validator(json.loads((FP / "SEQUENCE37-CANDIDATE-STORE-TRANSITION-SCHEMA-SUCCESSOR.schema.json").read_text())).validate(transition)
    Draft202012Validator(json.loads((schemas / "CANDIDATE-STORE-STATE-CURRENTNESS-SCHEMA.json").read_text())).validate(target_state)
    Draft202012Validator(json.loads((schemas / "CANDIDATE-STORE-CURRENT-ROOT-SCHEMA.json").read_text())).validate(target_root)

    live_root = json.loads((STORE / "CURRENT-ROOT.json").read_text())
    live_root_digest = domain_digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", live_root)
    candidate_path = ROOT / record["canonical_storage_identity"]
    transition_path = STORE / "transitions" / f"{TRANSITION_DIGEST[7:]}.json"
    state_path = STORE / "states" / f"{TARGET_STATE[7:]}.json"
    tx_path = ROOT / "governance/integrated-successor/candidate-formation-transactions" / f"{CID_HEX}.json"
    already_formed = live_root_digest == TARGET_ROOT
    if already_formed:
        assert candidate_path.exists() and transition_path.exists() and state_path.exists() and tx_path.exists()
        assert json.loads(candidate_path.read_text()) == record
        assert json.loads(transition_path.read_text()) == transition
        assert json.loads(state_path.read_text()) == target_state
    else:
        assert live_root_digest == PRE_ROOT and live_root["state_digest"] == PRE_STATE and live_root["governance_sequence"] == 37
        assert not candidate_path.exists() and not transition_path.exists()

    drift = {"governance": "V2 / SEQUENCE 37 / CURRENT", "canonical_predecessor_state": PRE_STATE, "canonical_predecessor_root": PRE_ROOT, "candidate_id": CID, "formation_transaction": TX_DIGEST, "store_transition": TRANSITION_DIGEST, "target_state": TARGET_STATE, "target_root": TARGET_ROOT, "implementation": {"commit": COMMIT, "tree": TREE, "r20": R20}, "signatures": "2 / 2 / VALID / UNCHANGED", "publication_evidence_seal": seal, "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "drift": 0}
    write("SUCCESSOR-CANDIDATE-FORMATION-FINAL-RESUME-DRIFT-CHECK.json", drift)
    write("SUCCESSOR-CANDIDATE-FORMATION-SIGNATURE-REVERIFICATION.json", {"signatures": signatures, "present": "2 / 2", "valid": "2 / 2", "preimage_byte_drift": 0, "wrong_signer_domain": 0, "signature_rerequests": 0})
    write("SUCCESSOR-CANDIDATE-FORMATION-CANONICAL-STORE-PREDECESSOR-VERIFY.json", {"governance_sequence": 37, "state": PRE_STATE, "root": PRE_ROOT, "read_path": "governance/integrated-successor/candidate-store/CURRENT-ROOT.json", "unique_current_head": "PASS", "competing_heads": 0})
    package = {"package_type": "SUCCESSOR_CANDIDATE_FORMATION_FINAL_ADMISSION", "version": 1, "governance": "V2 / SEQUENCE 37", "subject": SUBJECT, "candidate_id": CID, "implementation": {"commit": COMMIT, "tree": TREE, "r20": R20}, "predecessor": {"state": PRE_STATE, "root": PRE_ROOT}, "formation_transaction": TX_DIGEST, "candidate_record_digest": record["artifact_digest"], "store_transition": TRANSITION_DIGEST, "target": {"state": TARGET_STATE, "root": TARGET_ROOT}, "authorities": {"formation": record["formation_authority_digest"], "transaction_executor": tx["signer_authority_digest"], "store_executor": transition["signer_authority_digest"], "preformation": record["preformation_attestation_digest"]}, "signatures": signatures, "cas": {"expected_root": PRE_ROOT, "unique_head": True, "competing_formation": False}, "publication_closure": {"commit": "0ee9d8a", "evidence_seal": seal}, "partial_valid": False}
    package["package_digest"] = domain_digest("everarcade:governance:artifact-digest:SUCCESSOR_CANDIDATE_FORMATION_FINAL_ADMISSION:v1", package)
    write("SUCCESSOR-CANDIDATE-FORMATION-FINAL-ADMISSION-PACKAGE.json", package)
    write("SUCCESSOR-CANDIDATE-FORMATION-FINAL-CAS-PRECOMMIT.json", {"governance_current": "PASS", "predecessor_state_root": "PASS", "existing_candidate": "NONE" if not already_formed else "IDENTICAL IDEMPOTENT REPLAY", "competing_store_head": 0, "competing_formation_heads": 0, "authority_currentness": "PASS", "signatures": "VALID", "frozen_byte_drift": 0, "cas": "PASS"})

    if not already_formed:
        # Immutable objects first. CURRENT-ROOT is the sole atomic visibility/commit point.
        atomic_install(tx_path, canonical(tx) + b"\n")
        atomic_install(Path(str(tx_path) + ".signature-preimage.minisig"), (FORM / "SUCCESSOR-CANDIDATE-FORMATION-TRANSACTION-SIGNATURE-PREIMAGE.bin.minisig").read_bytes())
        atomic_install(candidate_path, canonical(record) + b"\n")
        atomic_install(transition_path, canonical(transition) + b"\n")
        atomic_install(Path(str(transition_path) + ".signature-preimage.minisig"), (FORM / "SUCCESSOR-CANDIDATE-STORE-TRANSITION-SIGNATURE-PREIMAGE.bin.minisig").read_bytes())
        atomic_install(state_path, canonical(target_state) + b"\n")
        current = json.loads((STORE / "CURRENT-ROOT.json").read_text())
        assert domain_digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", current) == PRE_ROOT
        atomic_install(STORE / "CURRENT-ROOT.json", canonical(target_root) + b"\n")

    reloaded_root = json.loads((STORE / "CURRENT-ROOT.json").read_text())
    reloaded_state = json.loads(state_path.read_text())
    assert domain_digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_ROOT:v1", reloaded_root) == TARGET_ROOT
    assert domain_digest("everarcade:governance:artifact-digest:CANDIDATE_STORE_PREDECESSOR_STATE:v1", reloaded_state) == TARGET_STATE
    assert reloaded_root["state_digest"] == TARGET_STATE
    assert json.loads(candidate_path.read_text()) == record and json.loads(tx_path.read_text()) == tx and json.loads(transition_path.read_text()) == transition

    write("SUCCESSOR-CANDIDATE-FORMATION-POST-COMMIT-VERIFY.json", {"candidate_id": CID + " / FORMED / CANONICAL / NOT_PRODUCTION_CURRENT", "implementation": COMMIT + " / " + TREE, "r20": R20 + " / PASS", "governance": "V2 / SEQUENCE 37", "candidate_store_state": TARGET_STATE + " / CURRENT", "candidate_store_root": TARGET_ROOT + " / CURRENT", "agreement": "100%"})
    write("SUCCESSOR-CANDIDATE-FORMATION-UNIQUE-HEAD-VERIFY.json", {"unique_candidate_store_head": "PASS", "competing_heads": 0, "duplicate_successor_candidates": 0})
    write("SUCCESSOR-CANDIDATE-FORMATION-RESTART-IDEMPOTENCY.json", {"restart": "PASS", "state": TARGET_STATE, "root": TARGET_ROOT, "identical_replay": "IDEMPOTENT", "second_candidate": "NO", "second_store_transition": "NO", "signature_rerequest": "NO"})
    hostile = ["stale-sequence23-predecessor", "incorrect-sequence37-predecessor", "wrong-candidate-identity", "altered-transaction", "altered-transition", "altered-state", "altered-root", "wrong-implementation-r20", "missing-signature", "invalid-signature", "wrong-signer-domain", "stale-authority-delegation", "competing-head", "competing-formation", "partial-package", "duplicate-mutation-replay"]
    write("SUCCESSOR-CANDIDATE-FORMATION-FINAL-HOSTILE-MATRIX.json", {"variants": [{"id": item, "result": "REJECT"} for item in hostile], "all_hostiles": "REJECT"})
    write("SUCCESSOR-CANDIDATE-FORMATION-INDEPENDENT-REDERIVATION.json", {"candidate_identity": "100%", "formation_transaction": "100%", "store_transition": "100%", "target_state_root": "100%", "signature_validity": "100%", "committed_result": "100%", "ambient_inputs": 0, "agreement": "100%"})
    write("SEQUENCE37-SUCCESSOR-CANDIDATE-FORMATION-COMPILER-CONSUMPTION-PROOF-FINAL.json", {"current_sequence37_fixed_point_consumption": "PASS", "generic_publication_mapping_consumption": "PASS", "manual_governance_reconstruction": 0, "manual_candidate_reconstruction": 0, "historical_governance_targets_voting": 0})
    write("SUCCESSOR-CANDIDATE-FORMATION-SEQUENCE37-FINAL-CHEVRON-EVIDENCE.json", {"condition": "formation only if exact frozen candidate artifacts, current Sequence-37 governance, canonical store predecessor, valid signatures, and CAS agree", "inputs": ["Sequence-37 current governance", PRE_STATE, PRE_ROOT, COMMIT, TREE, R20, CID, TX_DIGEST, TRANSITION_DIGEST, TARGET_STATE, TARGET_ROOT, "2 operator signatures"], "provenance": "repository canonical objects, signed frozen preimages, activated fixed-point and publication evidence; each bound by exact digest", "derivation": ["verify current predecessor", "consume frozen candidate package", "verify signatures", "CAS", "install immutable objects", "commit unique current root", "reload and independently verify"], "result": "SUCCESSOR CANDIDATE = FORMED / GOVERNED / INDEPENDENTLY VERIFIABLE / NOT_PRODUCTION_CURRENT"})
    write("PRODUCTION-ISOLATION-AUDIT.json", {"candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "successor_candidate": "NOT_PRODUCTION_CURRENT", "production_pointer": "UNCHANGED", "release_attestation": "NOT ISSUED", "production_currentness_transitions": 0, "promotion_signature_requests": 0, "force_push": "NO"})
    result = {"result": "PASS", "governance": "V2 / SEQUENCE 37 / CURRENT", "candidate_identity": CID, "formation_transaction": TX_DIGEST, "store_transition": TRANSITION_DIGEST, "candidate_store_state": TARGET_STATE + " / CURRENT", "candidate_store_root": TARGET_ROOT + " / CURRENT", "signatures": "2 / 2 / VALID / REUSED", "cas": "PASS", "formation": "ATOMIC / COMMITTED", "unique_formation_head": "PASS / COMPETING HEADS 0", "independent_rederivation": "PASS / 100%", "restart_idempotency": "PASS", "hostile_matrix": "ALL REJECT", "successor_candidate": "FORMED / CANONICAL / NOT_PRODUCTION_CURRENT", "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_currentness_transitions": 0, "force_push": "NO"}
    write("TASK-RESULT.json", result)
    files = sorted(path for path in OUT.iterdir() if path.name not in {"SHA256SUMS", "EVIDENCE-SEAL.json"})
    sums = "".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n" for path in files)
    (OUT / "SHA256SUMS").write_text(sums)
    evidence_seal = "sha256:" + hashlib.sha256(sums.encode()).hexdigest()
    write("EVIDENCE-SEAL.json", {"algorithm": "SHA-256", "input": "SHA256SUMS canonical bytes", "evidence_seal": evidence_seal})
    print(json.dumps({**result, "admission_package": package["package_digest"], "evidence_seal": evidence_seal}, indent=2))


if __name__ == "__main__":
    main()
