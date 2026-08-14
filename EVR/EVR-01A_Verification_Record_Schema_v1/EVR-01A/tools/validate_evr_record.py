#!/usr/bin/env python3
import json,sys
from pathlib import Path
try:
 from jsonschema import Draft202012Validator,FormatChecker
except ImportError:
 print("Install jsonschema: python -m pip install jsonschema",file=sys.stderr);raise SystemExit(2)
class DuplicateKeyError(ValueError):pass
def pairs(p):
 d={}
 for k,v in p:
  if k in d:raise DuplicateKeyError(f"duplicate key: {k}")
  d[k]=v
 return d
def load(p):
 with Path(p).open(encoding="utf-8") as f:return json.load(f,object_pairs_hook=pairs)
def semantic(r):
 e=[];v=r["verdict"]["class"]
 bad=[s["stage_id"] for s in r["verification"]["stages"] if s["required"] and s["status"] in {"FAIL","BLOCKED","NOT_RUN"}]
 if v in {"PASS","PASS_WITH_DEBT","PASS_WITH_CONDITIONS"} and bad:e.append("passing verdict conflicts with required stages: "+", ".join(bad))
 if v=="PASS_WITH_DEBT" and not r["residuals"]:e.append("PASS_WITH_DEBT requires residuals")
 if v=="PASS_WITH_CONDITIONS" and not r["conditions"]:e.append("PASS_WITH_CONDITIONS requires conditions")
 if r["package"]["signing"]["status"]=="SIGNED" and r["package"]["signing"].get("verified") is not True:e.append("SIGNED requires verified=true")
 cid=r["candidate"]["candidate_id"]
 if r["verdict"]["candidate_id"]!=cid:e.append("verdict candidate mismatch")
 for x in r["evidence"]:
  if x["candidate_id"]!=cid:e.append(x["evidence_id"]+" candidate mismatch")
 ids={x["evidence_id"] for x in r["evidence"]};refs=set(r["verdict"]["evidence_refs"])
 for s in r["verification"]["stages"]:refs.update(s["evidence_refs"])
 for f in r["findings"]:refs.update(f["evidence_refs"])
 miss=sorted(refs-ids)
 if miss:e.append("unknown evidence refs: "+", ".join(miss))
 return e
if len(sys.argv)!=3:print("Usage: validate_evr_record.py SCHEMA RECORD",file=sys.stderr);raise SystemExit(2)
try:s=load(sys.argv[1]);r=load(sys.argv[2])
except Exception as x:print("INVALID JSON:",x,file=sys.stderr);raise SystemExit(1)
errs=sorted(Draft202012Validator(s,format_checker=FormatChecker()).iter_errors(r),key=lambda x:list(x.path))
for x in errs:print("SCHEMA ERROR ["+".".join(map(str,x.path))+"]:",x.message,file=sys.stderr)
sem=semantic(r)
for x in sem:print("SEMANTIC ERROR:",x,file=sys.stderr)
if errs or sem:raise SystemExit(1)
print("VALID EVR-01A RECORD:",sys.argv[2])
