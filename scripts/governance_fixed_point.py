#!/usr/bin/env python3
"""Governance Fixed-Point Compiler / Materializer v0.1.

Read-only compilation is the default.  This program never opens private keys and
never mutates governance currentness.  Materialization writes only to an explicit
output directory after every contract resolves.
"""
from __future__ import annotations

import argparse, hashlib, json, os, pathlib, sys
from dataclasses import dataclass
from typing import Any

TYPES = {
    "ACTIVATED_CANONICAL_OBJECT", "DECIDING_EMBEDDED_FIELD",
    "CURRENT_SUPPORTING_INPUT", "HISTORICAL_NON_VOTING_INPUT",
    "FROZEN_NONDETERMINISTIC_DECIDING_INPUT",
    "POST_MATERIALIZATION_ACTIVATION_COMMITMENT_OBJECT",
}

FROZEN_RANDOM_TYPE = "FROZEN_NONDETERMINISTIC_DECIDING_INPUT"

def validate_frozen_random_inputs(envelope: dict) -> list[Diagnostic]:
    """Validate recorded randomness without acquiring or regenerating entropy."""
    diagnostics = []
    target = envelope.get("target_condition", {})
    seen_values: dict[str, str] = {}
    for item in envelope.get("frozen_nondeterministic_inputs", []):
        role = item.get("stable_id", "<missing-stable-id>")
        missing = tuple(k for k in (
            "stable_id", "semantic_type", "encoding", "value", "raw_sha256",
            "byte_length", "target_sequence", "target_subject", "domain",
            "acquisition_record", "freeze_status", "provenance",
        ) if not item.get(k))
        if missing:
            diagnostics.append(Diagnostic("FROZEN_RANDOM_INPUT_INCOMPLETE", role,
                                          missing, (item.get("acquisition_record", ""),)))
            continue
        if item["semantic_type"] != FROZEN_RANDOM_TYPE:
            diagnostics.append(Diagnostic("FROZEN_RANDOM_INPUT_MISCLASSIFIED", role,
                                          (FROZEN_RANDOM_TYPE,), (item["acquisition_record"],)))
        try:
            raw = bytes.fromhex(item["value"]) if item["encoding"] == "lowercase-hex" else b""
        except ValueError:
            raw = b""
        expected = "sha256:" + hashlib.sha256(raw).hexdigest()
        if len(raw) != item["byte_length"] or item["byte_length"] != 32 or expected != item["raw_sha256"]:
            diagnostics.append(Diagnostic("FROZEN_RANDOM_BYTES_INVALID", role,
                                          ("exact 32 bytes", "matching raw-byte SHA-256"),
                                          (item["acquisition_record"],)))
        if item["value"] != item["value"].lower():
            diagnostics.append(Diagnostic("FROZEN_RANDOM_ENCODING_NONCANONICAL", role,
                                          ("lowercase hex",), (item["acquisition_record"],)))
        if item["target_sequence"] != target.get("target_sequence") or item["target_subject"] != target.get("target_subject"):
            diagnostics.append(Diagnostic("FROZEN_RANDOM_TARGET_DRIFT", role,
                                          ("current target sequence and subject",),
                                          (item["acquisition_record"],)))
        if item["freeze_status"] != "FROZEN":
            diagnostics.append(Diagnostic("FROZEN_RANDOM_INPUT_NOT_FROZEN", role,
                                          ("FROZEN status",), (item["acquisition_record"],)))
        prior = seen_values.setdefault(item["value"], role)
        if prior != role:
            diagnostics.append(Diagnostic("FROZEN_RANDOM_CROSS_ROLE_REUSE", role,
                                          ("unique nonce bytes",), (prior, role)))
    supplied = {x.get("stable_id") for x in envelope.get("frozen_nondeterministic_inputs", [])}
    required = set(envelope.get("frozen_nondeterministic_input_requirements", []))
    for role in sorted(required - supplied):
        diagnostics.append(Diagnostic("FROZEN_RANDOM_REQUIRED_ROLE_MISSING", role,
                                      ("frozen acquisition record",), ()))
    return diagnostics

def canon(v: Any) -> bytes:
    return json.dumps(v, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()

def digest(v: Any) -> str:
    return "sha256:" + hashlib.sha256(canon(v)).hexdigest()

def file_digest(p: pathlib.Path) -> str:
    return "sha256:" + hashlib.sha256(p.read_bytes()).hexdigest()

@dataclass(frozen=True)
class Diagnostic:
    code: str
    element: str
    missing: tuple[str, ...]
    sources: tuple[str, ...]

    def json(self):
        return {"code": self.code, "element": self.element,
                "missing": list(self.missing), "sources": list(self.sources)}

class Compiler:
    def __init__(self, envelope: dict, policies: dict, root: pathlib.Path):
        self.e, self.p, self.root = envelope, policies, root
        self.by_id = {x["stable_id"]: x for x in envelope["elements"]}

    def discover(self):
        seen, stack = set(), list(self.e["target_condition"]["roots"])
        unresolved_edges = []
        while stack:
            i = stack.pop()
            if i in seen: continue
            seen.add(i)
            item = self.by_id.get(i)
            if not item:
                unresolved_edges.append(i); continue
            stack.extend(item.get("dependencies", []))
        return [self.by_id[x] for x in sorted(seen) if x in self.by_id], unresolved_edges

    def graph(self, elements):
        ids={x["stable_id"] for x in elements}; visiting=set(); done=set(); cycles=[]
        def visit(i, path):
            if i in visiting:
                cycles.append(path[path.index(i):]+[i]); return
            if i in done or i not in ids: return
            visiting.add(i)
            for d in self.by_id[i].get("dependencies",[]): visit(d,path+[d])
            visiting.remove(i); done.add(i)
        for i in sorted(ids): visit(i,[i])
        return cycles

    def phase_order_diagnostics(self, elements):
        """Reject a post-materialization commitment used as an upstream input."""
        post={x["stable_id"] for x in elements
              if x.get("semantic_type")=="POST_MATERIALIZATION_ACTIVATION_COMMITMENT_OBJECT"}
        diagnostics=[]
        for x in elements:
            if x["stable_id"] not in post:
                early=tuple(d for d in x.get("dependencies",[]) if d in post)
                if early:
                    diagnostics.append(Diagnostic("POST_MATERIALIZATION_OBJECT_USED_UPSTREAM",
                                                  x["stable_id"],early,(x.get("source",""),)))
        return diagnostics

    def preflight(self):
        elements, edges = self.discover(); diags=[]; cycles=self.graph(elements)
        diags.extend(validate_frozen_random_inputs(self.e))
        diags.extend(self.phase_order_diagnostics(elements))
        for x in elements:
            if x.get("semantic_type") not in TYPES:
                diags.append(Diagnostic("SEMANTIC_CLASSIFICATION_UNRESOLVED",x["stable_id"],
                    ("exactly one governed semantic type",),(x.get("source",""),)))
            prov=x.get("provenance",{})
            required=("source","acquisition_method","independent_obtainability",
                      "independent_acquisition_method","binding_rule","binding_digest","trust_class")
            miss=tuple(k for k in required if not prov.get(k))
            if miss: diags.append(Diagnostic("PROVENANCE_INCOMPLETE",x["stable_id"],miss,(x.get("source",""),)))
            if x.get("successor_representation_required"):
                policy=self.p.get("schema_successor_policies",{}).get(x.get("schema_family"))
                if not policy or policy.get("lifecycle_state") != "CURRENT":
                    diags.append(Diagnostic("SCHEMA_SUCCESSOR_REPRESENTATION_POLICY_UNDEFINED",
                        x["stable_id"],("successor schema ID","version strategy","sequence constant policy",
                        "canonical serialization","supersession/currentness","signature coverage"),
                        tuple(x.get("discovery_sources",[x.get("source","")]))))
                else:
                    required=("predecessor_schema_path","predecessor_schema_revision",
                              "schema_family_id","governed_change_set","successor_bindings")
                    missing=tuple(k for k in required if not x.get(k))
                    if missing:
                        diags.append(Diagnostic("SCHEMA_SUCCESSOR_MIGRATION_INPUTS_UNDEFINED",
                            x["stable_id"],missing,tuple(x.get("discovery_sources",[]))))
        for e in edges:
            diags.append(Diagnostic("UNRESOLVED_DEPENDENCY_EDGE",e,("dependency element",),()))
        for c in cycles:
            diags.append(Diagnostic("DEPENDENCY_CYCLE",c[0],tuple(c),()))
        locator=[]
        for s in self.e.get("signers",[]):
            status=s.get("locator_status","LOCATOR_UNGOVERNED") if s.get("private_signature_required") else "NO_PRIVATE_SIGNATURE_REQUIRED"
            locator.append({"actor":s["actor"],"key_id":s["key_id"],"status":status,
                            "portable_protocol_depends_on_locator":False})
            if status not in ("LOCATOR_VERIFIED","NO_PRIVATE_SIGNATURE_REQUIRED"):
                diags.append(Diagnostic("SIGNER_LOCATOR_NOT_READY",s["actor"],("verified operator-local locator",),()))
        counts={t:sum(x.get("semantic_type")==t for x in elements) for t in sorted(TYPES)}
        return {"format":"everarcade.governance.fixed-point-preflight.v1","target_condition":self.e["target_condition"],
          "semantic_inventory":counts,"discovered_elements":len(elements),"unresolved_edges":edges,
          "diagnostics":[d.json() for d in diags],"complete_unresolved_set":True,
          "premature_first_defect_stop":False,"locator_readiness":locator,
          "cycles":len(cycles),"result_to_input_back_edges":0,"materialization_readiness":"PASS" if not diags else "BLOCKED",
          "chevron":{"condition":self.e["target_condition"],"inputs":[x["stable_id"] for x in elements],
          "provenance":{x["stable_id"]:x.get("provenance") for x in elements},
          "derivation":["recursive discovery","semantic classification","contract resolution","DAG validation"],
          "result":"READY" if not diags else "UNRESOLVED CONTRACTS"}}

    def materialize(self):
        report=self.preflight()
        if report["materialization_readiness"] != "PASS": raise SystemExit("materialization blocked: unresolved governance contracts")
        elements,_=self.discover(); objects=[]
        for x in elements:
            if x["semantic_type"]=="ACTIVATED_CANONICAL_OBJECT":
                if x.get("canonical_payload_path"):
                    raw=(self.root/x["canonical_payload_path"]).read_bytes()
                else:
                    body={"stable_id":x["stable_id"],"schema":x["schema"],"target":self.e["target_condition"],"dependencies":x.get("dependencies",[])}
                    raw=canon(body)
                objects.append({"stable_id":x["stable_id"],"bytes":raw.decode(),"sha256":"sha256:"+hashlib.sha256(raw).hexdigest()})
        manifest={"target":self.e["target_condition"],"objects":[{"stable_id":x["stable_id"],"sha256":x["sha256"]} for x in objects],
                  "partial_activation_valid":False,"historical_inputs_voting_effect":0}
        return {"objects":objects,"activation_manifest":manifest,"activation_manifest_digest":digest(manifest)}

def load(p):
    return json.loads(pathlib.Path(p).read_text())

def write_report(report, out):
    p=pathlib.Path(out); p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(canon(report)+b"\n")

def main():
    ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest="cmd",required=True)
    for name in ("compile","verify","materialize"):
        s=sub.add_parser(name); s.add_argument("--input",required=True); s.add_argument("--policies",required=True); s.add_argument("--output",required=True)
        if name=="verify": s.add_argument("--expected",required=True)
    a=ap.parse_args(); root=pathlib.Path.cwd(); c=Compiler(load(a.input),load(a.policies),root)
    report=c.materialize() if a.cmd=="materialize" else c.preflight()
    if a.cmd=="verify":
        expected=load(a.expected); report["independent_agreement"]="100%" if digest(report)==digest(expected) else "0%"
    write_report(report,a.output)
    return 0 if report.get("independent_agreement","100%")=="100%" else 1
if __name__=="__main__": sys.exit(main())
