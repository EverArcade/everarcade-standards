#!/usr/bin/env python3
import json,sys
from pathlib import Path
from jsonschema import Draft202012Validator,FormatChecker
class DuplicateKeyError(ValueError): pass
def hook(pairs):
 out={}
 for k,v in pairs:
  if k in out: raise DuplicateKeyError(k)
  out[k]=v
 return out
def load(p):
 with Path(p).open(encoding="utf-8") as f: return json.load(f,object_pairs_hook=hook)
def refs(x):
 out=[]
 if isinstance(x,dict):
  if "artifact_id" in x and "artifact_type" in x and set(x)<= {"artifact_id","artifact_type","digest","path"}: out.append(x)
  for v in x.values(): out+=refs(v)
 elif isinstance(x,list):
  for v in x: out+=refs(v)
 return out
def main():
 if len(sys.argv) not in (3,4): return 2
 sd=Path(sys.argv[1]); paths=sorted(Path(sys.argv[3]).glob("*.json")) if sys.argv[2]=="--suite" else [Path(sys.argv[2])]
 arts=[]; failed=False
 for p in paths:
  try: a=load(p)
  except Exception as e: print(f"INVALID JSON [{p}]: {e}",file=sys.stderr); failed=True; continue
  typ=a.get("artifact_type",""); sp=sd/(typ.replace("everarcade.evr.","")+".v1.schema.json")
  if not sp.is_file(): print(f"NO SCHEMA [{p.name}]: {typ}",file=sys.stderr); failed=True; continue
  errs=sorted(Draft202012Validator(load(sp),format_checker=FormatChecker()).iter_errors(a),key=lambda e:list(e.absolute_path))
  if errs:
   failed=True
   for e in errs: print(f"SCHEMA ERROR [{p.name}]: {e.message}",file=sys.stderr)
  else: arts.append(a); print(f"VALID EVR-01C ARTIFACT: {p.name}")
 if failed:return 1
 if len(paths)>1:
  by={a["artifact_id"]:a for a in arts}; es=[]
  if len(by)!=len(arts): es.append("duplicate artifact_id")
  if len({a["review_id"] for a in arts})!=1: es.append("multiple review_id values")
  if len({a["candidate_id"] for a in arts})!=1: es.append("multiple candidate_id values")
  for a in arts:
   for r in refs(a):
    t=by.get(r["artifact_id"])
    if not t: es.append(f"missing reference {r['artifact_id']}")
    elif t["artifact_type"]!=r["artifact_type"]: es.append(f"type mismatch {r['artifact_id']}")
  for a in arts:
   if a["artifact_type"]=="everarcade.evr.verdict":
    if a["verdict_class"]=="PASS_WITH_CONDITIONS" and not a["condition_refs"]: es.append("PASS_WITH_CONDITIONS requires condition_refs")
    if a["verdict_class"]=="PASS_WITH_DEBT" and not a["residual_refs"]: es.append("PASS_WITH_DEBT requires residual_refs")
  if len([a for a in arts if a["artifact_type"]=="everarcade.evr.verification-record"])!=1: es.append("exactly one verification-record required")
  if es:
   for e in es: print("SEMANTIC ERROR:",e,file=sys.stderr)
   return 1
  print(f"VALID EVR-01C ARTIFACT SUITE: {len(arts)} artifacts")
 return 0
if __name__=="__main__": raise SystemExit(main())
