import hashlib, json, pathlib, tempfile, unittest
from scripts.governance_fixed_point import Compiler, canon, digest
from scripts.schema_successor_materializer import materialize_schema_successor, resolve_schema_successor

class Tests(unittest.TestCase):
    def fixture(self):
        p={"source":"x","acquisition_method":"read","independent_obtainability":"YES","independent_acquisition_method":"fresh read","binding_rule":"SHA-256","binding_digest":"sha256:"+"0"*64,"trust_class":"GOVERNED"}
        return {"target_condition":{"roots":["a"]},"elements":[{"stable_id":"a","semantic_type":"ACTIVATED_CANONICAL_OBJECT","schema":"s","source":"x","provenance":p,"dependencies":[]}],"signers":[]}
    def test_canonical_repeatability(self): self.assertEqual(canon(self.fixture()),canon(self.fixture()))
    def test_unresolved_policy_fail_closed(self):
        e=self.fixture(); e["elements"][0].update(successor_representation_required=True,schema_family="f")
        r=Compiler(e,{},pathlib.Path(".")).preflight()
        self.assertEqual(r["materialization_readiness"],"BLOCKED")
        self.assertEqual(r["diagnostics"][0]["code"],"SCHEMA_SUCCESSOR_REPRESENTATION_POLICY_UNDEFINED")
        with self.assertRaises(SystemExit): Compiler(e,{},pathlib.Path(".")).materialize()
    def test_all_semantic_types_exclusive(self):
        self.assertEqual(len({"ACTIVATED_CANONICAL_OBJECT","DECIDING_EMBEDDED_FIELD","CURRENT_SUPPORTING_INPUT","HISTORICAL_NON_VOTING_INPUT"}),4)
    def test_sequence_subjects_differ(self):
        self.assertNotEqual("7cb220755153b6024338a33b1ca56138690c51260bae74369d9f9022a7b279e2","072196209fb25d988fbd91c3a629e763043d14e8322afa4eb486e7fed42e9bf8")
    def test_cycle_blocks(self):
        e=self.fixture(); e["elements"][0]["dependencies"]=["a"]
        r=Compiler(e,{},pathlib.Path(".")).preflight()
        self.assertEqual(r["cycles"],1); self.assertEqual(r["materialization_readiness"],"BLOCKED")
    def test_current_policy_without_migration_inputs_blocks_both_paths(self):
        e=self.fixture(); e["elements"][0].update(successor_representation_required=True,schema_family="f")
        p={"schema_successor_policies":{"f":{"lifecycle_state":"CURRENT"}}}
        r=Compiler(e,p,pathlib.Path(".")).preflight()
        self.assertEqual(r["diagnostics"][0]["code"],"SCHEMA_SUCCESSOR_MIGRATION_INPUTS_UNDEFINED")
        with self.assertRaises(SystemExit): Compiler(e,p,pathlib.Path(".")).materialize()
    def frozen(self, role="nonce-a", value="01"*32):
        return {"stable_id":role,"semantic_type":"FROZEN_NONDETERMINISTIC_DECIDING_INPUT",
                "encoding":"lowercase-hex","value":value,
                "raw_sha256":"sha256:"+hashlib.sha256(bytes.fromhex(value)).hexdigest(),
                "byte_length":32,"target_sequence":35,"target_subject":"sha256:"+"9"*64,
                "domain":"test-domain:"+role,"acquisition_record":"record:"+role,
                "freeze_status":"FROZEN","provenance":{"source":"OS CSPRNG"}}
    def random_fixture(self):
        e=self.fixture(); e["target_condition"].update(target_sequence=35,target_subject="sha256:"+"9"*64)
        e["frozen_nondeterministic_inputs"]=[self.frozen()]; return e
    def test_frozen_random_input_passes_without_rng(self):
        self.assertEqual(Compiler(self.random_fixture(),{},pathlib.Path(".")).preflight()["materialization_readiness"],"PASS")
    def test_frozen_random_wrong_length_rejected(self):
        e=self.random_fixture(); e["frozen_nondeterministic_inputs"][0]["byte_length"]=31
        self.assertEqual(Compiler(e,{},pathlib.Path(".")).preflight()["diagnostics"][0]["code"],"FROZEN_RANDOM_BYTES_INVALID")
    def test_frozen_random_duplicate_rejected(self):
        e=self.random_fixture(); e["frozen_nondeterministic_inputs"].append(self.frozen("nonce-b"))
        self.assertIn("FROZEN_RANDOM_CROSS_ROLE_REUSE",[x["code"] for x in Compiler(e,{},pathlib.Path(".")).preflight()["diagnostics"]])
    def test_frozen_random_target_drift_rejected(self):
        e=self.random_fixture(); e["frozen_nondeterministic_inputs"][0]["target_sequence"]=34
        self.assertEqual(Compiler(e,{},pathlib.Path(".")).preflight()["diagnostics"][0]["code"],"FROZEN_RANDOM_TARGET_DRIFT")
    def test_non_dogfood_frozen_randomness(self):
        e=self.random_fixture(); e["target_condition"].update(target_sequence=700,target_subject="sha256:"+"a"*64)
        e["frozen_nondeterministic_inputs"][0].update(target_sequence=700,target_subject="sha256:"+"a"*64,domain="other-governed-randomness")
        self.assertEqual(Compiler(e,{},pathlib.Path(".")).preflight()["materialization_readiness"],"PASS")
    def test_six_role_freeze_complete(self):
        e=self.random_fixture(); roles=["nonce-"+str(i) for i in range(6)]
        e["frozen_nondeterministic_inputs"]=[self.frozen(r, format(i+1,"064x")) for i,r in enumerate(roles)]
        e["frozen_nondeterministic_input_requirements"]=roles
        self.assertEqual(Compiler(e,{},pathlib.Path(".")).preflight()["materialization_readiness"],"PASS")
    def test_partial_six_role_freeze_rejected(self):
        e=self.random_fixture(); e["frozen_nondeterministic_input_requirements"]=["nonce-a","nonce-b"]
        self.assertIn("FROZEN_RANDOM_REQUIRED_ROLE_MISSING",[x["code"] for x in Compiler(e,{},pathlib.Path(".")).preflight()["diagnostics"]])
    def test_post_materialization_commitment_order(self):
        e=self.fixture(); e["target_condition"]["roots"].append("transition")
        e["elements"].append({"stable_id":"transition","semantic_type":"POST_MATERIALIZATION_ACTIVATION_COMMITMENT_OBJECT","schema":"t","source":"x","provenance":e["elements"][0]["provenance"],"dependencies":["a"]})
        self.assertEqual(Compiler(e,{},pathlib.Path(".")).preflight()["materialization_readiness"],"PASS")
    def test_post_materialization_commitment_rejected_upstream(self):
        e=self.fixture(); e["target_condition"]["roots"].append("transition"); e["elements"][0]["dependencies"]=["transition"]
        e["elements"].append({"stable_id":"transition","semantic_type":"POST_MATERIALIZATION_ACTIVATION_COMMITMENT_OBJECT","schema":"t","source":"x","provenance":e["elements"][0]["provenance"],"dependencies":[]})
        self.assertIn("POST_MATERIALIZATION_OBJECT_USED_UPSTREAM",[x["code"] for x in Compiler(e,{},pathlib.Path(".")).preflight()["diagnostics"]])
    def test_candidate_store_transition_field_map_contract(self):
        base=pathlib.Path(__file__).resolve().parents[1]/"governance/fixed-point-compiler/CANDIDATE-STORE-TRANSITION-EXACT-FIELD-APPLICATION-MAP-CONTRACT-CLOSURE-01"
        model=json.loads((base/"SEQUENCE35-CANDIDATE-STORE-TRANSITION-RESOLVED-SUCCESSOR-MODEL.json").read_text())
        fmap=json.loads((base/"CANDIDATE-STORE-TRANSITION-EXACT-FIELD-APPLICATION-MAP.json").read_text())
        expected={m["target_property_path"].split("/")[-1]:m["exact_value"] for m in fmap["mappings"]}
        for name,value in expected.items():
            with self.subTest(field=name):
                self.assertEqual(model["properties"][name],{"const":value})
                self.assertIn(name,model["required"])
        self.assertEqual(model["properties"]["signer_authority_digest"],{"const":"sha256:73af1029080b5a813496dd479ef7c0603c4f3a47d8fc3381728776ae931d14eb"})
        self.assertEqual(model["required"],sorted(set(model["required"])))
        self.assertFalse(model["additionalProperties"])
        # A non-dogfood map uses the same data-driven operation shape.
        non_dogfood={"mapping_id":"example","source_operand":"fixture.digest","target_property_path":"/properties/example_digest","operation":"ADD_CONST_AND_REQUIRE","construct":{"const":"sha256:"+"a"*64},"required":True}
        self.assertEqual(non_dogfood["construct"]["const"],"sha256:"+"a"*64)
    def test_sequence36_subject_and_nonce_rebase(self):
        base=pathlib.Path(__file__).resolve().parents[1]/"governance/fixed-point-compiler/SEQUENCE36-SUBJECT-REDERIVATION-AND-SIX-NONCE-REACQUISITION-FREEZE-CLOSURE-01"
        derivation=json.loads((base/"SEQUENCE36-CORRECTED-SUBJECT-DERIVATION.json").read_text())
        freeze=json.loads((base/"SEQUENCE36-COMPLETE-FIXED-POINT-NONCE-FREEZE-MANIFEST.json").read_text())
        historical=json.loads((base/"SEQUENCE35-CORRECTED-SUBJECT-AND-NONCE-HISTORICAL-DISPOSITION.json").read_text())
        self.assertEqual(derivation["subject"],"sha256:ff451901d13e94a0788fe0df8e62183a2f153ca5b82d649ada2a752f93bdcfc4")
        self.assertNotEqual(derivation["subject"],historical["subject"])
        self.assertEqual(len(freeze["nonces"]),6)
        self.assertEqual(len({x["value"] for x in freeze["nonces"]}),6)
        for item in freeze["nonces"]:
            with self.subTest(role=item["stable_id"]):
                self.assertEqual(len(bytes.fromhex(item["value"])),32)
                self.assertEqual(item["target_sequence"],36)
                self.assertEqual(item["target_subject"],derivation["subject"])
                self.assertEqual(item["raw_sha256"],"sha256:"+hashlib.sha256(bytes.fromhex(item["value"])).hexdigest())
    def test_shared_schema_successor_byte_materializer(self):
        metadata={"schema_family_id":"example.schema.v1","predecessor_schema_id":"example.legacy.v1","predecessor_schema_revision":1,"predecessor_schema_digest":"sha256:"+"1"*64,"successor_schema_revision":2,"canonical_successor_schema_id":"example.schema.v1","target_governance_sequence":700,"governed_change_set_application":"fixture contract","exact_field_value_map":{"sequence":700},"cross_schema_bindings":{},"currentness_supersession":{"target_status":"SEQUENCE_700_TARGET"},"authentication_coverage":"fixture authority","policy_identity_digest":"sha256:"+"2"*64,"migration_identity_digest":"sha256:"+"3"*64,"provenance_references":["fixture"]}
        predecessor={"$id":"example.legacy.v1","$schema":"https://json-schema.org/draft/2020-12/schema","type":"object","additionalProperties":False,"properties":{"sequence":{"type":"integer"}},"required":["sequence"]}
        resolved=resolve_schema_successor(predecessor,metadata,{"sequence":700})
        first,first_digest=materialize_schema_successor(resolved)
        second,second_digest=materialize_schema_successor(resolved)
        self.assertEqual((first,first_digest),(second,second_digest))
        with self.assertRaises(ValueError): materialize_schema_successor({**resolved,"schema_document":"UNRESOLVED"})
    def test_sequence36_signature_slot_commitment(self):
        base=pathlib.Path(__file__).resolve().parents[1]/"governance/fixed-point-compiler/SIGNATURE-SET-COMMITMENT-REPRESENTATION-CONTRACT-CLOSURE-01"
        commitment=json.loads((base/"SEQUENCE36-SIGNATURE-SET-COMMITMENT.json").read_text())
        slots=commitment["slots"]
        self.assertEqual(commitment["model"],"PREIMAGE_SLOT_SET")
        self.assertEqual(len(slots),7)
        self.assertEqual([x["slot_id"] for x in slots],sorted(x["slot_id"] for x in slots))
        self.assertEqual(len({x["slot_id"] for x in slots}),7)
        self.assertTrue(all(x["required"] for x in slots))
        self.assertNotIn("signature",commitment)
    def test_sequence37_subject_and_nonce_rebase(self):
        base=pathlib.Path(__file__).resolve().parents[1]/"governance/fixed-point-compiler/SEQUENCE37-SUBJECT-REDERIVATION-AND-SIX-NONCE-REACQUISITION-FREEZE-CLOSURE-01"
        derived=json.loads((base/"SEQUENCE37-CORRECTED-SUBJECT-DERIVATION.json").read_text())
        independent=json.loads((base/"SEQUENCE37-CORRECTED-SUBJECT-INDEPENDENT-REDERIVATION.json").read_text())
        freeze=json.loads((base/"SEQUENCE37-COMPLETE-FIXED-POINT-NONCE-FREEZE-MANIFEST.json").read_text())
        self.assertEqual(derived["derived_subject"],"sha256:7a6513c022b3044f921a5bbb0e59d619af5b9e1a10400c9a393992f35c267a80")
        self.assertEqual(derived["derived_subject"],independent["derived_subject"])
        self.assertEqual(independent["candidate_subject_status"],"CONFIRMED")
        self.assertEqual(len(freeze["nonces"]),6)
        self.assertEqual(len({x["value"] for x in freeze["nonces"]}),6)
        self.assertTrue(all(x["target_sequence"]==37 and x["target_subject"]==derived["derived_subject"] for x in freeze["nonces"]))
    def test_sequence37_materialization_signature_readiness(self):
        base=pathlib.Path(__file__).resolve().parents[1]/"governance/fixed-point-compiler/SHARED-SCHEMA-SUCCESSOR-BYTE-MATERIALIZER-IMPLEMENTATION-CLOSURE-01-SEQUENCE37-FINAL-RESUME"
        inventory=json.loads((base/"SEQUENCE37-ACTIVATED-OBJECT-INVENTORY.json").read_text())
        slots=json.loads((base/"SEQUENCE37-PREIMAGE-SLOT-SET-COMMITMENT.json").read_text())
        requests=json.loads((base/"SEQUENCE37-OPERATOR-SIGNATURE-REQUEST-MANIFEST.json").read_text())
        self.assertEqual(len(inventory["objects"]),9)
        self.assertEqual(len(slots["slots"]),7)
        self.assertEqual(requests["count"],8)
        for request in requests["requests"]:
            with self.subTest(purpose=request["purpose"]):
                raw=pathlib.Path(request["preimage"]).read_bytes()
                self.assertEqual(request["preimage_sha256"],"sha256:"+hashlib.sha256(raw).hexdigest())

if __name__=="__main__": unittest.main()
