#!/usr/bin/env python3
"""Shared, policy-neutral canonical schema-successor byte materializer."""
from __future__ import annotations
import hashlib, json
from copy import deepcopy

REQUIRED_RESULT_FIELDS={"schema_family_id","predecessor_schema_id","predecessor_schema_revision","predecessor_schema_digest","successor_schema_revision","canonical_successor_schema_id","target_governance_sequence","governed_change_set_application","exact_field_value_map","cross_schema_bindings","currentness_supersession","authentication_coverage","policy_identity_digest","migration_identity_digest","provenance_references","schema_document"}

def canonical_bytes(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")

def _contains_sentinel(value):
    if isinstance(value,str): return value in {"UNRESOLVED","TBD","PLACEHOLDER"}
    if isinstance(value,list): return any(_contains_sentinel(x) for x in value)
    if isinstance(value,dict): return any(_contains_sentinel(x) for x in value.values())
    return False

def resolve_schema_successor(predecessor, metadata, property_constants, required_additions=(), replace_required=True):
    """Apply only caller-supplied governed operations; makes no family decisions."""
    missing=REQUIRED_RESULT_FIELDS-{*metadata,"schema_document"}
    if missing: raise ValueError("incomplete resolver metadata: "+",".join(sorted(missing)))
    schema=deepcopy(predecessor)
    schema["$id"]=metadata["canonical_successor_schema_id"]
    schema["schema_revision"]=metadata["successor_schema_revision"]
    schema["x-predecessor-schema-digest"]=metadata["predecessor_schema_digest"]
    schema["x-successor-policy-digest"]=metadata["policy_identity_digest"]
    for name,value in property_constants.items(): schema.setdefault("properties",{})[name]={"const":value}
    if replace_required: schema["required"]=sorted(set(schema.get("required",[]))|set(required_additions))
    schema["status"]=metadata["currentness_supersession"]["target_status"]
    result={**metadata,"schema_document":schema}
    if _contains_sentinel(result): raise ValueError("unresolved sentinel rejected")
    return result

def materialize_schema_successor(resolved_successor):
    missing=REQUIRED_RESULT_FIELDS-set(resolved_successor)
    if missing or _contains_sentinel(resolved_successor): raise ValueError("partial/unresolved resolver result")
    raw=canonical_bytes(resolved_successor["schema_document"])
    return raw,"sha256:"+hashlib.sha256(raw).hexdigest()

def apply_governed_schema_change_set(predecessor, operations, cross_schema_bindings=None):
    """Apply an explicit governed field-operation map without family-specific semantics."""
    schema=deepcopy(predecessor); properties=schema.setdefault("properties",{})
    for item in operations:
        source=item["predecessor_path"].split("."); target=item["target_path"].split(".")
        if source[0]!="properties" or target[0]!="properties" or len(source)!=2 or len(target)!=2: raise ValueError("unsupported governed property path")
        name=source[1]; target_name=target[1]; operation=item["operation"]
        if name not in properties: raise ValueError("missing governed predecessor property: "+name)
        value=deepcopy(properties[name])
        if operation=="PRESERVE": pass
        elif operation=="REPLACE_CONST_WITH_REQUIRED_INSTANCE_BINDING":
            old=value.pop("const",None)
            fmt=item["type_format"]
            if fmt.startswith("^"): value={"pattern":fmt}
            elif fmt=="object": value={"type":"object"}
            elif fmt=="string": value={"type":"string"}
            elif old is None and ("pattern" in value or "type" in value): pass
            elif old is None: raise ValueError("replacement operation lacks a derivable predecessor representation")
            elif isinstance(old,bool): value={"type":"boolean"}
            elif isinstance(old,int): value={"type":"integer","minimum":1}
            else: value={"type":"string","minLength":1}
        elif operation=="REBIND_BY_GOVERNED_CROSS_SCHEMA_MIGRATION":
            binding=(cross_schema_bindings or {}).get(target_name)
            if binding is None: raise ValueError("missing governed cross-schema binding: "+target_name)
            value={"const":binding}
        else: raise ValueError("unsupported governed operation: "+operation)
        if target_name!=name: properties.pop(name)
        properties[target_name]=value
    schema["required"]=sorted(set(item["target_path"].split(".")[1] for item in operations if item.get("required")))
    return schema
