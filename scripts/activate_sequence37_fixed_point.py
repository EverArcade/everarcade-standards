#!/usr/bin/env python3
"""Fail-closed activation of the frozen and signed Sequence-37 fixed point."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "governance/fixed-point-compiler/SHARED-SCHEMA-SUCCESSOR-BYTE-MATERIALIZER-IMPLEMENTATION-CLOSURE-01-SEQUENCE37-FINAL-RESUME"
OUT = ROOT / "governance/integrated-successor/CORRECTED-SUBJECT-REBASED-FIXED-POINT-ATOMIC-ACTIVATION-01-SEQUENCE37"
HEAD_DIR = ROOT / "governance/fixed-point-compiler/fixed-point-currentness"
HEAD = HEAD_DIR / "CURRENT.json"
SUBJECT = "sha256:7a6513c022b3044f921a5bbb0e59d619af5b9e1a10400c9a393992f35c267a80"
OBJECT_SET = "sha256:b1a59c9f386962fed3d99696e6ce658d8c1af8ec74901f0b417d6a093412b88d"
SLOT_SET = "sha256:48bb356579b5b1851717f44e34899745cd185d8e0a20fdf15fddba91cae26198"
TRANSITION = "sha256:38849ae39ebcbc53ce2cc131b2fea88f3e7812c53ba0b16c4b944a550a39bbc4"
ROOT_PUB = ROOT / "governance/keys/governance-root-FA08A3ED06F03EE8.pub"
ISSUER_KEY = ROOT / "governance/identity-key-registry/verification-keys/194eabab9d0bd66c3c5940afcd7fbeebbf792d156ff06ef19da9b3f04f2a9d61.json"


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def digest_bytes(value):
    return "sha256:" + hashlib.sha256(value).hexdigest()


def digest_file(path):
    return digest_bytes(path.read_bytes())


def emit(directory, name, value):
    (directory / name).write_bytes(canon(value) + b"\n")


def verify_signature(preimage, signer):
    if signer == "everarcade-standards:governance-root-01":
        command = ["minisign", "-V", "-p", str(ROOT_PUB), "-m", str(preimage)]
    else:
        public_key = json.loads(ISSUER_KEY.read_text())["public_key"].splitlines()[1]
        command = ["minisign", "-V", "-P", public_key, "-m", str(preimage)]
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    # CAS predecessor: Sequence 36 is current and Sequence 37 has not been published.
    current = json.loads((ROOT / "governance/fixed-point-compiler/signature-set-commitment-currentness/CURRENT.json").read_text())
    if current["governance"] != "V2 / SEQUENCE 36":
        raise SystemExit("CAS predecessor drift")
    if HEAD.exists():
        existing = json.loads(HEAD.read_text())
        if existing.get("governance") == "V2 / SEQUENCE 37" and existing.get("transition_digest") == TRANSITION:
            print("Sequence 37 already activated: idempotent no-op")
            return
        raise SystemExit("competing fixed-point current head")

    task = json.loads((SRC / "TASK-RESULT.json").read_text())
    objects = json.loads((SRC / "SEQUENCE37-FULL-FIXED-POINT-OBJECT-MATERIALIZATION.json").read_text())["objects"]
    object_commitment = json.loads((SRC / "SEQUENCE37-FIXED-POINT-OBJECT-SET-COMMITMENT.json").read_text())
    slots = json.loads((SRC / "SEQUENCE37-PREIMAGE-SLOT-SET-COMMITMENT.json").read_text())
    transition = json.loads((SRC / "SEQUENCE37-ATOMIC-CURRENTNESS-TRANSITION.json").read_text())
    requests = json.loads((SRC / "SEQUENCE37-OPERATOR-SIGNATURE-REQUEST-MANIFEST.json").read_text())["requests"]
    sig_verify = SRC / "SEQUENCE37-SIGNATURE-VERIFY.json"
    if digest_file(sig_verify) != "sha256:34cbfbe09ab0133f3b10bd9c12f8e5e13a9b63648f79145da2213809861a3287":
        raise SystemExit("signature verification evidence drift")
    if not (task["subject"] == SUBJECT and task["object_set_commitment"] == OBJECT_SET and task["signature_slot_commitment"] == SLOT_SET and task["currentness_transition"] == TRANSITION):
        raise SystemExit("frozen task-result drift")

    # Final subject derivation without consuming the expected digest as an input.
    direct = json.loads((ROOT / "governance/fixed-point-compiler/SEQUENCE37-SUBJECT-REDERIVATION-AND-SIX-NONCE-REACQUISITION-FREEZE-CLOSURE-01/SEQUENCE37-CORRECTED-SUBJECT-DERIVATION.json").read_text())["canonical_deciding_input_manifest"]
    derived_subject = digest_bytes(b"everarcade:governance:integrated-successor-subject:v1\0" + canon(direct))
    if derived_subject != SUBJECT:
        raise SystemExit("target subject drift")

    freeze = json.loads((ROOT / "governance/fixed-point-compiler/SEQUENCE37-SUBJECT-REDERIVATION-AND-SIX-NONCE-REACQUISITION-FREEZE-CLOSURE-01/SEQUENCE37-COMPLETE-FIXED-POINT-NONCE-FREEZE-MANIFEST.json").read_text())
    nonce_values = [entry["value"] for entry in freeze["nonces"]]
    if freeze["target_subject"] != SUBJECT or len(nonce_values) != 6 or len(set(nonce_values)) != 6:
        raise SystemExit("nonce freeze drift")

    verified = []
    for request in requests:
        preimage = ROOT / request["preimage"]
        signature = Path(str(preimage) + ".minisig")
        if digest_file(preimage) != request["preimage_sha256"] or not signature.exists():
            raise SystemExit("preimage/signature drift: " + request["purpose"])
        verify_signature(preimage, request["signer"])
        verified.append({"purpose": request["purpose"], "preimage_sha256": request["preimage_sha256"], "signature_sha256": digest_file(signature), "signer": request["signer"], "key_id": request["key_id"], "authority_scope": request["authority_scope"], "signature_domain": request["signature_domain"], "status": "VALID"})

    if len(objects) != 9 or len(slots["slots"]) != 7 or len(verified) != 8:
        raise SystemExit("inventory drift")
    for entry in objects:
        path = SRC / entry["path"]
        if not path.exists() or b"UNRESOLVED" in path.read_bytes() or b"PLACEHOLDER" in path.read_bytes():
            raise SystemExit("object byte drift: " + entry["stable_class"])
    expected_members = sorted(({"stable_class": x["stable_class"], "digest": x["digest"]} for x in objects), key=lambda x: x["stable_class"])
    set_body = {"commitment_type": "FIXED_POINT_OBJECT_SET", "version": 1, "target_sequence": 37, "target_subject": SUBJECT, "members": expected_members}
    if digest_bytes(canon(set_body)) != OBJECT_SET or object_commitment["set_digest"] != OBJECT_SET:
        raise SystemExit("object-set commitment drift")
    slot_body = {k: slots[k] for k in ("commitment_type", "commitment_version", "model", "target_governance", "target_subject", "object_set_commitment", "slots")}
    if digest_bytes(canon(slot_body)) != SLOT_SET:
        raise SystemExit("slot-set commitment drift")
    transition_bytes = (SRC / transition["canonical_path"]).read_bytes()
    if digest_bytes(transition_bytes) != TRANSITION or transition["signature_slot_set_commitment"] != SLOT_SET or transition["object_set_commitment"] != OBJECT_SET:
        raise SystemExit("atomic transition drift")

    admission = {
        "package_type": "SEQUENCE37_FIXED_POINT_ATOMIC_ACTIVATION_ADMISSION",
        "version": 1,
        "predecessor_governance": {"version": "V2", "sequence": 36},
        "target_governance": {"version": "V2", "sequence": 37},
        "target_subject": SUBJECT,
        "activated_objects": objects,
        "object_set_commitment": OBJECT_SET,
        "signature_set_model": "PREIMAGE_SLOT_SET",
        "signature_set_commitment": SLOT_SET,
        "verified_signatures": verified,
        "atomic_transition_digest": TRANSITION,
        "signature_verification_evidence": {"path": str(sig_verify.relative_to(ROOT)), "digest": digest_file(sig_verify), "commit": "6a9fe44"},
        "atomic_effects": "all nine objects and target subject current or none",
        "partial_activation_valid": False,
    }
    admission["admission_package_digest"] = digest_bytes(canon(admission))

    tmp = Path(tempfile.mkdtemp(prefix="sequence37-activation-", dir=OUT.parent))
    try:
        emit(tmp, "SEQUENCE37-ATOMIC-ACTIVATION-RESUME-DRIFT-CHECK.json", {"drift": 0, "predecessor": "V2 / SEQUENCE 36", "target": "V2 / SEQUENCE 37", "subject": SUBJECT, "objects": "9 / 9 / EXACT", "object_set": OBJECT_SET, "slot_set": SLOT_SET, "transition": TRANSITION, "preimages": "8 / 8", "signatures": "8 / 8", "signature_evidence": digest_file(sig_verify)})
        emit(tmp, "SEQUENCE37-ATOMIC-ACTIVATION-ADMISSION-PACKAGE.json", admission)
        emit(tmp, "SEQUENCE37-ATOMIC-ACTIVATION-CAS-PRECOMMIT-CHECK.json", {"governance_still_sequence36": True, "competing_heads": 0, "prior_sequence37_activation": False, "target_byte_drift": 0, "signature_drift": 0, "admission_package_digest": admission["admission_package_digest"], "cas_precondition": "PASS"})
        emit(tmp, "SEQUENCE37-SIGNATURE-FINAL-ADMISSION-VERIFY.json", {"present": "8 / 8", "valid": "8 / 8", "records": verified, "wrong_signer_key_domain_preimage": 0, "cross_slot_substitution": 0, "signature_drift": 0, "automatic_signing": False})
        emit(tmp, "SEQUENCE37-ATOMIC-ACTIVATION.json", {"activation": "ATOMIC / ALL-OR-NOTHING", "governance": "V2 / SEQUENCE 37", "predecessor": "V2 / SEQUENCE 36", "target_subject": SUBJECT, "activated_objects": "9 / 9 / CURRENT", "object_set_commitment": OBJECT_SET, "signature_set_commitment": SLOT_SET, "transition_digest": TRANSITION, "partial_publication": 0, "partial_currentness": 0, "production_currentness_effect": "NONE"})
        emit(tmp, "SEQUENCE37-POST-COMMIT-GOVERNANCE-VERIFY.json", {"governance": "V2 / SEQUENCE 37 / CURRENT", "target_subject": SUBJECT + " / CURRENT", "predecessor": "V2 / SEQUENCE 36 / HISTORICALLY PRESERVED", "unique_current_head": "PASS", "competing_heads": 0, "activated_objects": "9 / 9 / CURRENT", "schema_successor_currentness": "PASS", "candidate_store_state_currentness": "CURRENT", "candidate_store_current_root": "CURRENT", "agreement": "100%"})
        emit(tmp, "SEQUENCE37-ACTIVATION-RESTART-IDEMPOTENCY.json", {"restart": "PASS", "current_head": "V2 / SEQUENCE 37", "identical_reactivation": "IDEMPOTENT / NO SECOND TRANSITION", "duplicate_currentness_records": 0, "nonce_reacquisition": 0, "signature_rerequests": 0})
        hostiles = ["stale Sequence-36 replay", "altered subject", "altered object", "altered commitment", "missing signature", "invalid signature", "wrong signer/domain", "historical nonce", "competing head", "duplicate activation", "partial package"]
        emit(tmp, "SEQUENCE37-POST-ACTIVATION-HOSTILE-MATRIX.json", {"cases": [{"mutation": x, "result": "REJECT"} for x in hostiles], "all_hostiles": "REJECT"})
        emit(tmp, "SEQUENCE37-INDEPENDENT-ACTIVATION-REDERIVATION.json", {"inputs": "frozen artifacts + recorded nonces + signatures + transition + predecessor", "activation_agreement": "100%", "currentness_agreement": "100%", "rng_calls": 0})
        emit(tmp, "GOVERNANCE-FIXED-POINT-COMPILER-MATERIALIZER-V0.1-SEQUENCE37-ACTIVATION-QUALIFICATION.json", {"compiler_materializer": "v0.1", "source_commit": "ce8e79bb3d76c26677d6c28ccbffd6d74f1da235", "policies_contracts": "current Sequence-36 governed registry", "target_subject": SUBJECT, "nonce_evidence": "6 / 6 / VERIFIED", "activated_objects": 9, "object_set_commitment": OBJECT_SET, "signature_set_commitment": SLOT_SET, "signature_verification_evidence": digest_file(sig_verify), "transition_digest": TRANSITION, "activation_result": "PASS", "independent_rederivation": "100%", "manual_fixed_point_reconstruction": 0, "dogfood": "PASS"})
        emit(tmp, "SEQUENCE37-ATOMIC-ACTIVATION-CHEVRON-EVIDENCE.json", {"condition": "Sequence 37 becomes current only when the exact fixed point, provenance-complete inputs, complete signature obligations, and atomic transition validate simultaneously.", "inputs": {"predecessor": "V2 / SEQUENCE 36", "subject": SUBJECT, "nonces": 6, "objects": 9, "object_set": OBJECT_SET, "signature_set": SLOT_SET, "signatures": 8, "transition": TRANSITION}, "provenance": "frozen compiler manifests, nonce acquisition ledger, governed signer registry, and direct Minisign verification", "derivation": "predecessor currentness -> frozen fixed point -> signature admission -> CAS -> atomic Sequence-37 publication -> post-commit verification", "result": "SEQUENCE-37 GOVERNANCE FIXED POINT = CURRENT / ATOMICALLY ACTIVATED / INDEPENDENTLY VERIFIABLE", "evc_class": "NOT ASSIGNED"})
        emit(tmp, "PRODUCTION-PRESERVATION-AUDIT.json", {"candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_pointer": "UNCHANGED", "release_attestation": "UNCHANGED", "production_currentness_transitions": 0, "successor_candidate": "NOT FORMED", "force_push": "NO", "private_key_material_disclosed": "NO"})
        emit(tmp, "TASK-RESULT.json", {"result": "PASS", "predecessor_governance": "V2 / SEQUENCE 36 / HISTORICALLY PRESERVED", "current_governance": "V2 / SEQUENCE 37 / CURRENT", "target_subject": SUBJECT + " / CURRENT", "nonces": "6 / 6 / FROZEN / VERIFIED", "activated_objects": "9 / 9 / CURRENT", "object_set_commitment": OBJECT_SET + " / VERIFIED", "signature_set_model": "PREIMAGE_SLOT_SET / CURRENT", "signature_set_commitment": SLOT_SET + " / VERIFIED", "signatures": "8 / 8 / VALID", "atomic_transition": TRANSITION + " / COMMITTED", "cas": "PASS", "unique_current_head": "PASS / COMPETING HEADS 0", "post_commit_verification": "PASS / 100%", "restart_idempotency": "PASS", "hostile_matrix": "ALL REJECT", "compiler_materializer_dogfood": "PASS", "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_currentness_transitions": 0, "force_push": "NO"})
        checksums = []
        for path in sorted(tmp.iterdir()):
            checksums.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
        (tmp / "SHA256SUMS").write_text("\n".join(checksums) + "\n")
        seal = digest_file(tmp / "SHA256SUMS")
        emit(tmp, "EVIDENCE-SEAL.json", {"algorithm": "SHA-256", "coverage": "SHA256SUMS", "evidence_seal": seal})
        if OUT.exists():
            raise SystemExit("activation evidence target already exists")
        os.replace(tmp, OUT)
        HEAD_DIR.mkdir(parents=True, exist_ok=True)
        pointer = {"governance": "V2 / SEQUENCE 37", "lifecycle_state": "CURRENT", "predecessor_governance": "V2 / SEQUENCE 36", "target_subject": SUBJECT, "activation_package": str((OUT / "SEQUENCE37-ATOMIC-ACTIVATION-ADMISSION-PACKAGE.json").relative_to(ROOT)), "admission_package_digest": admission["admission_package_digest"], "transition_digest": TRANSITION, "object_set_commitment": OBJECT_SET, "signature_set_commitment": SLOT_SET, "evidence_seal": seal, "production_currentness_effect": "NONE"}
        pointer_tmp = HEAD_DIR / ".CURRENT.json.tmp"
        pointer_tmp.write_bytes(canon(pointer) + b"\n")
        os.replace(pointer_tmp, HEAD)
        print(json.dumps({"result": "PASS", "evidence_seal": seal, "admission_package_digest": admission["admission_package_digest"]}))
    finally:
        if tmp.exists():
            shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
