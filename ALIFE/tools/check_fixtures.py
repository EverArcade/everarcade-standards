#!/usr/bin/env python3
"""Draft ALIFE fixture checker; not EVR certification."""
import json,pathlib,sys,re
root=pathlib.Path(__file__).resolve().parents[1]
def unique(p):
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d: raise ValueError("duplicate key "+k)
   d[k]=v
  return d
 return json.loads(p.read_text(),object_pairs_hook=pairs)
def check(x):
 e=[];d=x.get("domain",{});ev=x.get("events",[]);p=x.get("profile")
 required=("schema_version","artifact_digest","model_digest","profile","replay_mode","verification_status","scientific_validation_status","evidence_refs","events","domain")
 e.extend("missing:"+k for k in required if k not in x)
 if e:return e
 for k in ("artifact_digest","model_digest"):
  if not isinstance(x[k],str) or not re.fullmatch("sha256:[a-f0-9]{64}",x[k]):e.append("bad_digest")
 if x["schema_version"]!="0.1.0-draft":e.append("bad_version")
 if x["replay_mode"] not in ("deterministic_recomputation","recorded_trace","non_reproducible"):e.append("bad_replay_mode")
 if x["verification_status"] not in ("NOT_TESTED","PASS","FAIL","INCONCLUSIVE"):e.append("bad_verification_status")
 if x["scientific_validation_status"] not in ("NOT_TESTED","VALIDATED_FOR_CONTEXT","FAILED","INCONCLUSIVE"):e.append("bad_validation_status")
 if not isinstance(ev,list) or not isinstance(d,dict):return e+["bad_type"]
 if any(not isinstance(z,dict) or type(z.get("t"))!=int or z["t"]<0 for z in ev):return e+["bad_event"]
 ts=[z["t"] for z in ev]
 if ts!=sorted(set(ts)):e.append("event_order")
 if p=="ALIFE-01":
  if any(z.get("kind")=="action" and z["t"]>d.get("terminal_at",10**30) for z in ev):e.append("terminal_action")
  if any(z.get("kind")=="action" and not z.get("authority_ref") for z in ev):e.append("missing_authority")
 elif p=="ALIFE-02":
  if sum(d.get("resource_deltas",[]))!=0:e.append("resource_imbalance")
  graph={}
  for a,b in d.get("lineage",[]):graph.setdefault(a,[]).append(b)
  seen=set();active=set()
  def visit(n):
   if n in active:return True
   if n in seen:return False
   active.add(n)
   if any(visit(v) for v in graph.get(n,[])):return True
   active.remove(n);seen.add(n);return False
  if any(visit(n) for n in graph):e.append("lineage_cycle")
 elif p=="ALIFE-03":
  if not re.fullmatch("sha256:[a-f0-9]{64}",d.get("learning_rule_digest","")):e.append("unpinned_learning")
 elif p=="ALIFE-04":
  if d.get("input_unit")!=d.get("expected_unit"):e.append("unit_mismatch")
  if d.get("solver_stable") is not True:e.append("solver_unstable")
 elif p=="ALIFE-05":
  if type(d.get("prediction_at"))!=int or type(d.get("outcome_visible_at"))!=int or d["prediction_at"]>=d["outcome_visible_at"]:e.append("prospective_leakage")
  if any(z.get("source_t",z["t"])>z["t"] for z in ev):e.append("future_measurement")
 elif p=="ALIFE-06":
  if not re.fullmatch("sha256:[a-f0-9]{64}",d.get("protocol_digest","")):e.append("protocol_unpinned")
  if d.get("negative_results_declared")!=d.get("negative_results_preserved"):e.append("negative_results_missing")
  if d.get("independent_review") and d.get("reviewer_id")==d.get("investigator_id"):e.append("reviewer_conflict")
 elif p=="ALIFE-07":
  if d.get("validation_dataset")=="training" and x["scientific_validation_status"]=="VALIDATED_FOR_CONTEXT":e.append("training_leakage")
  if x["scientific_validation_status"]=="VALIDATED_FOR_CONTEXT" and not d.get("calibration_evidence_ref"):e.append("calibration_missing")
 elif p=="ALIFE-08":
  if any(z.get("kind")=="assimilation" and not z.get("authorized") for z in ev):e.append("unauthorized_input")
  if d.get("public_receipt_contains_sensitive_data"):e.append("privacy_leak")
 else:e.append("unknown_profile")
 if x["verification_status"]=="PASS" and not x["evidence_refs"]:e.append("pass_without_evidence")
 return e
def main():
 manifest=unique(root/"fixtures"/"manifest.json");passed=0
 for c in manifest["cases"]:
  try: errors=check(unique(root/"fixtures"/"cases"/c["file"]))
  except Exception as ex:errors=["parse:"+str(ex)]
  outcome="REJECT" if errors else "ACCEPT"
  ok=outcome==c["expected"] and (c["expected_error"] is None or c["expected_error"] in errors)
  print(("PASS" if ok else "FAIL"),c["id"],outcome,",".join(errors));passed+=ok
 print(str(passed)+"/"+str(len(manifest["cases"]))+" fixture expectations met (draft checker only)")
 return 0 if passed==len(manifest["cases"]) else 1
if __name__=="__main__":sys.exit(main())
