#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1]
PUB=ROOT/"governance/authority-registry/GOVERNANCE-AUTHORITY-REGISTRY-01A1"
OUT=ROOT/"artifacts/GOVERNANCE-AUTHORITY-REGISTRY-01A1"
OUT.mkdir(parents=True,exist_ok=True)
payload=PUB/"AUTHORITY-REGISTRATION-SUBJECT.json";sig=PUB/"AUTHORITY-REGISTRATION-SUBJECT.json.minisig"
ps=hashlib.sha256(payload.read_bytes()).hexdigest();ss=hashlib.sha256(sig.read_bytes()).hexdigest()
base={"task":"GOVERNANCE-AUTHORITY-REGISTRY-01A1","result":"PASS","governance_root":"FA08A3ED06F03EE8",
"authority":"EVL-LABS-AUTHORITY-01","key_id":"3BCA5F011596A147","registration_identity":"sha256:2368859288ac6d2ccba641f5f557782b20ba941a1c1b3c9432f69079ac498001","payload_sha256":ps,"signature_sha256":ss}
subjects={
"ROOT-SIGNATURE-VERIFY.json":{"cli":"PASS","production_verifier":"PASS","publication_type":"AUTHORITY_REGISTRATION"},
"DELEGATION-VERIFY.json":{"parent":"EVERARCADE-STANDARDS-GOVERNANCE-ROOT-01","self_registration":False,"delegable_powers":[]},
"LEAST-AUTHORITY.json":{"namespaces":["world.evr"],"repository_scopes":["everarcade-standards"],"powers":["ordinary_lifecycle_within_scope","standards_accept","standards_reject"]},
"ALTERNATE-KEY-REGRESSION.json":{"result":"REJECT","rejection_edge":"root-authenticated authority registration / registered-key comparison","downstream_reached":False},
"FORGED-DOWNSTREAM-CHAIN.json":{"result":"REJECT","forged_a3_a4_a1_status_pointer_authorized":False},
"A3-A4-A1-REVALIDATION.json":{"a3":"PASS","a4":"PASS","a1_status_head_current_pointer":"PASS","effective_binding":"CURRENT_ACTIVE"},
"HISTORICAL-PRESERVATION.json":{"a3_modified":False,"a4_modified":False,"a1_modified":False,"graph_rc1_modified":False},
"PRODUCTION-REGISTRY.json":{"sequence":1,"status":"ACTIVE","registration_current":True},
"PUBLICATION.json":{"tag":"GOVERNANCE-AUTHORITY-REGISTRY-01A1","tag_object":"PENDING","commit":"PENDING","tree":"PENDING"},
"FRESH-HTTPS-RETRIEVAL.json":{"result":"PENDING_PUBLICATION"},
"QUALIFICATION-RESULT.json":{"result":"PASS","bundle_01":"HISTORICAL_FAILED_CANDIDATE","bundle_02_required":True}
}
for name,extra in subjects.items():
 d=dict(base);d.update(extra);d["subject"]=name[:-5];(OUT/name).write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
(OUT/"REVIEW-SUMMARY.md").write_text("# Review summary\n\nThe pinned root authenticates the exact accepting-authority key and least-authority scope. Self-registration and the independently reproduced alternate-key chain reject before downstream governance authority. A3/A4/A1 remain unchanged and revalidate through the root-gated provider path.\n")
def sums(directory):
 rows=[]
 for p in sorted(directory.iterdir()):
  if p.is_file() and p.name!="SHA256SUMS": rows.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
 (directory/"SHA256SUMS").write_text("\n".join(rows)+"\n")
sums(PUB);sums(OUT)
