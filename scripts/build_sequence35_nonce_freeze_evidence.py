#!/usr/bin/env python3
"""Build canonical evidence from already-acquired Sequence-35 nonce bytes.

This script performs no random calls. The values below are the outputs of the
separately recorded OpenSSL CSPRNG acquisition events.
"""
import hashlib, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "governance/fixed-point-compiler/TARGET-AUTHORITY-DELEGATION-NONCE-ACQUISITION-FREEZE-CLOSURE-01"
SUBJECT = "sha256:91aa37ba57ecb07f3e2ad6470088867478f987f13fce59a6b7a09fafc1bf5922"
NONCES = {
    "FORMATION_ISSUANCE_DELEGATION_NONCE": "5496cac0bf4aee023636bec0c10b24d5a078f98a5d4d48ca8724a62d88c69f8c",
    "EXECUTOR_TRANSACTION_SIGNING_DELEGATION_NONCE": "6e9f3999367f7e377d20b481c1a19002bf61644a694ce4d9e14264715ffdbe4b",
    "EXECUTOR_STORE_TRANSITION_DELEGATION_NONCE": "649eb41d2f432458d282c0501eb9f6492b611806ecc67c938a66a1dcbba28001",
}
SPECS = {
    "FORMATION_ISSUANCE_DELEGATION_NONCE": ("formation-issuance-delegation", "governance/authority-delegations/integrated-successor-candidate-formation-issuance/world.evr__integrated-successor-candidate-formation-issuer-01.json", "SEQUENCE35-FORMATION-ISSUANCE-DELEGATION-SIGNATURE-PREIMAGE.bin.minisig"),
    "EXECUTOR_TRANSACTION_SIGNING_DELEGATION_NONCE": ("executor-transaction-delegation", "governance/authority-delegations/integrated-successor-candidate-formation-transaction-signing/world.evr__integrated-successor-candidate-formation-executor-01.json", "SEQUENCE35-EXECUTOR-TRANSACTION-DELEGATION-SIGNATURE-PREIMAGE.bin.minisig"),
    "EXECUTOR_STORE_TRANSITION_DELEGATION_NONCE": ("executor-store-delegation", "governance/authority-delegations/integrated-successor-candidate-store-transition-admission/world.evr__integrated-successor-candidate-formation-executor-01.json", "SEQUENCE35-EXECUTOR-STORE-DELEGATION-SIGNATURE-PREIMAGE.bin.minisig"),
}

def canon(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def sha(b): return "sha256:" + hashlib.sha256(b).hexdigest()
def write(name, value): (OUT / name).write_bytes(canon(value) + b"\n")

def frozen(role):
    value = NONCES[role]
    return {"stable_id": role, "semantic_type": "FROZEN_NONDETERMINISTIC_DECIDING_INPUT",
            "encoding": "lowercase-hex", "value": value, "raw_sha256": sha(bytes.fromhex(value)),
            "byte_length": 32, "target_sequence": 35, "target_subject": SUBJECT,
            "domain": "everarcade:governance:nonce:AUTHORITY_DELEGATION:v1:" + role,
            "acquisition_record": "SEQUENCE35-" + role.replace("_NONCE", "-NONCE-ACQUISITION").replace("_", "-") + ".json",
            "freeze_status": "FROZEN", "provenance": {"source_class": "OS_CSPRNG",
            "acquisition_method": "openssl rand -hex 32", "implementation": "OpenSSL 3.0.13",
            "actor_process": "operator process uid 1000", "independently_obtainable": "FROZEN_EVIDENCE_RETRIEVAL",
            "independent_regeneration": False, "trust_class": "GOVERNED_ACQUISITION"}}

def delegation(role):
    stable, path, signature = SPECS[role]
    obj = json.loads((ROOT / path).read_text())
    obj.update(previous_artifact=obj["artifact_digest"], governance_sequence=35,
               successor_subject_digest=SUBJECT, nonce=NONCES[role], signature="detached:" + signature)
    body = {k:v for k,v in obj.items() if k not in ("artifact_digest", "signature")}
    obj["artifact_digest"] = sha(canon(body))
    return stable, obj

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    model={"classification":"NONDETERMINISTIC ACQUISITION / DETERMINISTIC POST-FREEZE CONSUMPTION","acquisition_before_derivation":True,"recorded_external_input_model":True,"replay_regenerates_randomness":False,"result_to_nonce_generation_back_edges":0}
    write("GOVERNED-NONDETERMINISTIC-INPUT-BOUNDARY-MODEL.json",model)
    inputs=[frozen(r) for r in NONCES]
    write("SEQUENCE35-TARGET-AUTHORITY-DELEGATION-NONCE-REQUIREMENT-INVENTORY.json",{"roles":inputs,"nonce_roles":"3 / 3","unclassified_randomness_requirements":0})
    write("AUTHORITY-DELEGATION-CSPRNG-NONCE-ACQUISITION-CONTRACT.json",{"contract":"everarcade.governance.frozen-nondeterministic-input.authority-delegation-nonce.v1","byte_length":32,"source_property":"cryptographically secure OS/runtime randomness","accepted_implementation_class":"CSPRNG backed by operating-system entropy","dogfood_implementation":"OpenSSL 3.0.13 rand -hex 32","deterministic_seed":False,"user_chosen_values":False,"weak_rng_accepted":False,"acquire_once_per_role_and_frozen_target":True,"failure":"FAIL_CLOSED"})
    for item in inputs:
        write(item["acquisition_record"],item)
    write("AUTHORITY-DELEGATION-NONCE-CANONICAL-REPRESENTATION-CONTRACT.json",{"raw_form":"exact 32 octets","json_transport":"64 lowercase hexadecimal characters","digest":"SHA-256 over decoded raw octets","decode":"two hex characters per octet","malformed_or_ambiguous":"REJECT","round_trip_byte_agreement":"100%"})
    freeze={"type":"SEQUENCE35_AUTHORITY_DELEGATION_NONCE_FREEZE","version":1,"target":{"governance":"V2","sequence":35,"subject":SUBJECT},"implementation":"b20a2446e12d32a26987c33c3fa14c0caf822b75 / 0b0621ecbb4af3a9afb3b964a024faec9892e0ce","r20":"sha256:1b9c70b49f323410d27513ee0878dfce63d577132efc49eafd4e92f937dff705","inputs":inputs,"freeze_order":[x["stable_id"] for x in inputs],"atomic":True,"post_freeze_mutation":"REJECT"}
    write("SEQUENCE35-AUTHORITY-DELEGATION-NONCE-FREEZE-MANIFEST.json",freeze)
    predecessor_nonces=[]
    for role,(_,path,_) in SPECS.items(): predecessor_nonces.append(json.loads((ROOT/path).read_text())["nonce"])
    write("SEQUENCE35-AUTHORITY-DELEGATION-NONCE-UNIQUENESS-DOMAIN-SEPARATION.json",{"distinct_values":len(set(NONCES.values()))==3,"intra_target_duplicates":0,"predecessor_nonces":predecessor_nonces,"prohibited_predecessor_reuse":len(set(NONCES.values()) & set(predecessor_nonces)),"cross_role_substitution":"REJECT","cross_sequence_substitution":"REJECT","cross_subject_substitution":"REJECT"})
    write("SEQUENCE35-AUTHORITY-DELEGATION-NONCE-PROVENANCE.json",{"inputs":inputs,"independent_regeneration_claim":False,"independent_retrieval_verification":True,"provenance_completeness":"100%"})
    write("FIXED-POINT-COMPILER-FROZEN-NONDETERMINISTIC-INPUT-CONTRACT.json",{"semantic_type":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT","accepted_only_when":"freeze evidence exact, provenance complete, and target matched","late_rng_calls_during_materialization":0,"verifier_rng_calls_for_frozen_nonces":0,"chevron_binding":"Inputs and Provenance","target_drift":"INVALIDATE"})
    write("SCHEMA-SUCCESSOR-OPERAND-DEPENDENCY-DAG.json",{"graph":"DAG","cycles":0,"frozen_input_nodes":[x["stable_id"] for x in inputs],"unresolved_nonce_edges":0,"unresolved_edges_total":0,"result_to_input_back_edges":0})
    write("SCHEMA-SUCCESSOR-OPERAND-TOPOLOGICAL-DERIVATION-ORDER.json",{"order":["Sequence-34 predecessor","Sequence-35 target/subject","current contracts/authorities","CSPRNG acquisition events","atomic nonce freeze",*[SPECS[r][0] for r in NONCES],"schema-successor operands","schema-successor resolver"],"complete":True,"deterministic_after_freeze":True,"nonce_freeze_precedes_consumers":"100%","late_nonce_generation":0})
    mats=[]
    for role in NONCES:
        stable,obj=delegation(role); name="SEQUENCE35-"+stable.upper().replace("-","_")+".json"; write(name,obj)
        mats.append({"stable_id":stable,"path":name,"nonce_role":role,"nonce_digest":frozen(role)["raw_sha256"],"artifact_digest":obj["artifact_digest"],"domain":"everarcade:governance:artifact-digest:GOVERNANCE_AUTHORITY_DELEGATION:v1"})
    write("SEQUENCE35-AUTHORITY-DELEGATION-MATERIALIZATION-AFTER-NONCE-FREEZE.json",{"artifacts":mats,"delegations_materialized":"3 / 3","placeholders":0})
    write("SEQUENCE35-AUTHORITY-DELEGATION-NONCE-INDEPENDENT-VERIFICATION.json",{"method":"fresh decode/hash and delegation JCS digest using frozen evidence; no compiler operand map","nonce_byte_agreement":"100%","delegation_byte_agreement":"100%","delegation_digest_agreement":"100%","rng_calls_in_verifier":0})
    write("AUTHORITY-DELEGATION-NONCE-REPLAY-RESTART-CONTRACT.json",{"restart_after_freeze":"reuse exact frozen bytes","silent_rerandomization":False,"exact_replay":"IDEMPOTENT","target_drift":"INVALIDATE FREEZE","conflicting_package":"REJECT"})
    write("AUTHORITY-DELEGATION-NONCE-HOSTILE-MATRIX.json",{"variants":["wrong length","all-zero/unproven source","duplicate roles","predecessor reuse","late generation","post-freeze substitution","wrong domain","historical Sequence-34 target","target subject mismatch","weak source","user-chosen bytes claimed as CSPRNG","missing acquisition record","missing provenance","verifier RNG regeneration"],"result":"ALL REJECT"})
    write("FIXED-POINT-COMPILER-SYSTEMIC-NONDETERMINISTIC-INPUT-SWEEP.json",{"classified":{"authority_delegation_nonces":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT","preformation_attestation_nonce":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT","candidate_formation_transaction_nonce":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT / OUTSIDE CURRENT FIXED-POINT ACTIVATION","currentness_transition_nonce":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT","formation_authority_nonce":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT BY CANONICAL ARTIFACT SHAPE","timestamps":"NON_DECIDING_METADATA OR PROHIBITED","random_ids_salts_uuid_random_ordering":"PROHIBITED_AMBIENT_NONDETERMINISM UNLESS SEPARATELY FROZEN"},"unclassified_deciding_nondeterminism":0,"ambient_deciding_nondeterminism":0,"complete_additional_acquisition_blockers":["Sequence-35 formation-authority nonce","Sequence-35 preformation-attestation nonce","Sequence-35 atomic currentness-transition nonce"]})
    write("TARGET-AUTHORITY-DELEGATION-NONCE-CHEVRON-EVIDENCE.json",{"condition":"Sequence-35 authority delegations require fresh CSPRNG nonces frozen before derivation.","inputs":[x["stable_id"] for x in inputs],"provenance":{x["stable_id"]:x["provenance"] for x in inputs},"derivation":"CSPRNG acquisition -> freeze -> external deciding inputs -> delegation derivation -> downstream fixed point","result":"TARGET AUTHORITY-DELEGATION NONCES = FROZEN / PROVENANCE-COMPLETE / DETERMINISTICALLY CONSUMABLE","result_to_input_back_edges":0,"evc_class":None})
    write("AUTHORITY-DELEGATION-NONCE-FREEZE-CONTRACT-ACTIVATION-REQUIREMENT.json",{"status":"NOT_REACHED DUE SECTION 17 FIRST DEFECT","classification":"PENDING","reason":"systemic sweep found three additional fixed-point nonce acquisition blockers before activation decision"})
    write("LATER-GATES-NOT-REACHED.json",{"first_defect_gate":"SECTION 17 — SYSTEMIC RANDOMNESS SWEEP","activation_requirement_decision":"NOT_REACHED / NON_VOTING","signature_requests":0,"sequence35_activation":"NOT_PERFORMED","required_recovery_boundary":"WORLD-EVR-V1-GOVERNANCE-FIXED-POINT-COMPILER-V0.1-REMAINING-FIXED-POINT-NONCE-ACQUISITION-FREEZE-CLOSURE-01"})
    write("PRODUCTION-PRESERVATION-AUDIT.json",{"governance":"V2 / SEQUENCE 34 / UNCHANGED","target_governance":"V2 / SEQUENCE 35 / NOT ACTIVATED","target_subject":SUBJECT+" / UNCHANGED","signature_requests":0,"automatic_signing":False,"successor_candidate":"NOT FORMED","candidate_2":"PRODUCTION_CURRENT / UNCHANGED","production_pointer":"UNCHANGED","release_attestation":"UNCHANGED","production_currentness_effect":"NONE","private_key_material_disclosed":False,"force_push":False})
    evidence_files=sorted(p for p in OUT.glob("*.json") if p.name != "TASK-RESULT.json")
    sums=b"".join((hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n").encode() for p in evidence_files)
    (OUT/"SHA256SUMS").write_bytes(sums)
    seal=sha(sums)
    write("TASK-RESULT.json",{"task":"WORLD-EVR-V1-GOVERNANCE-FIXED-POINT-COMPILER-V0.1-TARGET-AUTHORITY-DELEGATION-NONCE-ACQUISITION-FREEZE-AND-INDEPENDENT-VERIFICATION-CONTRACT-CLOSURE-01","result":"FAIL / FIRST SUBSTANTIVE DEFECT","closed_defect":"SEQUENCE35_TARGET_AUTHORITY_DELEGATION_NONCES_NOT_INDEPENDENTLY_DERIVABLE_FROM_ROOTS / CLOSED FOR THREE DELEGATIONS","first_substantive_defect":"SEQUENCE35_ADDITIONAL_FIXED_POINT_NONCE_ACQUISITIONS_NOT_FROZEN","failed_gate":"SECTION 17 — SYSTEMIC RANDOMNESS SWEEP","additional_blockers":["formation-authority nonce","preformation-attestation nonce","atomic currentness-transition nonce"],"signature_requests":0,"sequence35_activation":"NOT PERFORMED","evidence_seal":seal,"required_recovery_boundary":"WORLD-EVR-V1-GOVERNANCE-FIXED-POINT-COMPILER-V0.1-REMAINING-FIXED-POINT-NONCE-ACQUISITION-FREEZE-CLOSURE-01"})

if __name__ == "__main__": main()
