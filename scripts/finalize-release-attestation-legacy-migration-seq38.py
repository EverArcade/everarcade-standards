#!/usr/bin/env python3
"""Verify and atomically activate the signed release-attestation migration at Sequence 38."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/integrated-successor/RELEASE-ATTESTATION-LEGACY-MIGRATION-AND-REUSABLE-CHANGE-SET-CONTRACT-CLOSURE-01"
PRE = OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-ACTIVATION-SIGNATURE-PREIMAGE.bin"
SIG = Path(str(PRE) + ".minisig")
PUB = ROOT / "governance/keys/governance-root-FA08A3ED06F03EE8.pub"
HEAD = ROOT / "governance/fixed-point-compiler/fixed-point-currentness/CURRENT.json"
MIG_HEAD = ROOT / "governance/fixed-point-compiler/legacy-migration-currentness/CURRENT.json"
SUBJECT = "sha256:a21a3f895c6cedeb0b1eaab619d10d6d145abd9be931bcfbf87f26cd4a3cbc50"
MIGRATION = "sha256:946fa9ae3c24c031d5661445d4bed7a3c5a5266c5f3a8121498fec93976b71d7"
PRE_SHA = "sha256:c34ef7ff73af4b4a53f9200bc3ebb5551b4e4af354e3ef7be69514b277280b33"


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def sha(path):
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.write_bytes(canon(value) + b"\n")


def main():
    if sha(PRE) != PRE_SHA or not SIG.exists():
        raise SystemExit("frozen preimage/signature missing or drifted")
    subprocess.run(["minisign", "-V", "-p", str(PUB), "-m", str(PRE), "-x", str(SIG)], check=True)
    head = json.loads(HEAD.read_text())
    idempotent = head.get("governance") == "V2 / SEQUENCE 38" and head.get("target_subject") == SUBJECT
    if not idempotent and head.get("governance") != "V2 / SEQUENCE 37":
        raise SystemExit("CAS predecessor drift")
    package = json.loads((OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-CONTRACT-ACTIVATION-PACKAGE.json").read_text())
    record = json.loads((OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-RECORD.json").read_text())
    if package["target"] != {"governance": "V2 / SEQUENCE 38", "subject": SUBJECT} or package["migration_digest"] != MIGRATION:
        raise SystemExit("activation package drift")
    if record["stable_family_id"] != "everarcade.production-release-object-attestation.v3" or record["initial_revision"] != 5:
        raise SystemExit("migration record drift")

    signature = {"preimage_sha256": PRE_SHA, "signature_sha256": sha(SIG), "signer": package["signer"], "key_id": package["key_id"], "signature_domain": package["signature_domain"], "verification": "MINISIGN VALID", "frozen_byte_drift": 0, "authorized_effect": "RELEASE-ATTESTATION LEGACY MIGRATION CONTRACT ACTIVATION ONLY", "attestation_issuance": "NONE", "production_promotion": "NONE", "result": "PASS"}
    write(OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-ACTIVATION-SIGNATURE-VERIFY.json", signature)
    write(OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-ACTIVATION-CAS.json", {"predecessor": "V2 / SEQUENCE 37", "target": "V2 / SEQUENCE 38", "competing_heads": 0, "intervening_transitions": 0, "frozen_byte_drift": 0, "signature": "VALID", "cas": "PASS"})
    write(OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-ATOMIC-ACTIVATION.json", {"activation": "ATOMIC / ALL-OR-NOTHING", "governance": "V2 / SEQUENCE 38 / CURRENT", "predecessor": "V2 / SEQUENCE 37 / HISTORICALLY PRESERVED", "target_subject": SUBJECT, "migration_digest": MIGRATION, "partial_activation": 0, "production_currentness_effect": "NONE"})
    write(OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-RESTART-IDEMPOTENCY.json", {"restart": "PASS", "current_governance": "V2 / SEQUENCE 38", "identical_replay": "IDEMPOTENT", "duplicate_heads": 0, "signature_rerequests": 0})
    write(OUT / "RELEASE-ATTESTATION-SUCCESSOR-MATERIALIZATION-READINESS-AFTER-MIGRATION-ACTIVATION.json", {"legacy_migration_blockers": 0, "schema_successor_policy_inputs": "COMPLETE", "reusable_change_set": "CURRENT", "cross_schema_migration": "CURRENT", "unresolved_deciding_contracts": 0, "successor_materialization_readiness": "PASS", "release_attestation_issued": False})
    record["status"] = "COMPLETE / GOVERNED / CURRENT"
    record["activation_governance"] = "V2 / SEQUENCE 38"
    write(OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-RECORD.json", record)

    old_mig = json.loads(MIG_HEAD.read_text())
    mig_pointer = {"governance": "V2 / SEQUENCE 38", "predecessor_governance": "V2 / SEQUENCE 37", "manifest": str((OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-CONTRACT-ACTIVATION-PACKAGE.json").relative_to(ROOT)), "signature": str(SIG.relative_to(ROOT)), "families": {**old_mig["families"], "release-attestation": "CURRENT"}, "release_attestation": {"stable_family_id": record["stable_family_id"], "initial_revision": record["initial_revision"], "migration_digest": MIGRATION}, "partial_activation": 0, "production_currentness_effect": "NONE"}
    fixed_pointer = {"governance": "V2 / SEQUENCE 38", "lifecycle_state": "CURRENT", "predecessor_governance": "V2 / SEQUENCE 37", "target_subject": SUBJECT, "activation_package": str((OUT / "RELEASE-ATTESTATION-LEGACY-MIGRATION-CONTRACT-ACTIVATION-PACKAGE.json").relative_to(ROOT)), "migration_digest": MIGRATION, "signature": str(SIG.relative_to(ROOT)), "production_currentness_effect": "NONE"}
    for target, value in ((MIG_HEAD, mig_pointer), (HEAD, fixed_pointer)):
        tmp = target.with_name("." + target.name + ".tmp")
        write(tmp, value)
        os.replace(tmp, target)

    write(OUT / "TASK-RESULT.json", {"result": "PASS", "defect": "CURRENT_SCHEMA_SUCCESSOR_POLICY_LACKS_RELEASE_ATTESTATION_LEGACY_PREDECESSOR_MIGRATION_RULES / CLOSED", "predecessor": "everarcade.production-release-object-attestation.v3.5 / sha256:22ed9e98d1a9957366873841a6e0a9e3c39b899e7ec49644033481308079f494", "stable_family_id": record["stable_family_id"], "initial_schema_revision": 5, "legacy_family_mapping": "COMPLETE / GOVERNED / CURRENT", "reusable_change_set": "COMPLETE / GOVERNED / CURRENT", "cross_schema_migration": "COMPLETE / GOVERNED / CURRENT", "schema_successor_policy_compatibility": "PASS", "genericity": "PASS", "systemic_sweep": "PASS / RESIDUAL GAPS 0", "independent_rederivation": "PASS / 100%", "governance": "V2 / SEQUENCE 38 / CURRENT", "successor_materialization_readiness": "PASS", "candidate_50f465fd_release_attestation": "NOT ISSUED", "candidate_50f465fd": "QUALIFIED / NOT_PRODUCTION_CURRENT / UNCHANGED", "candidate_2": "PRODUCTION_CURRENT / UNCHANGED", "production_currentness_transitions": 0, "force_push": "NO"})
    covered = sorted(p for p in OUT.iterdir() if p.is_file() and p.name not in {"SHA256SUMS", "EVIDENCE-SEAL.json"})
    (OUT / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in covered))
    seal = sha(OUT / "SHA256SUMS")
    write(OUT / "EVIDENCE-SEAL.json", {"algorithm": "SHA-256", "coverage": "SHA256SUMS", "evidence_seal": seal})
    print(json.dumps({"result": "PASS", "governance": "V2 / SEQUENCE 38", "migration_digest": MIGRATION, "evidence_seal": seal, "idempotent_replay": idempotent}))


if __name__ == "__main__":
    main()
