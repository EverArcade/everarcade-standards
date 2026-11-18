#!/usr/bin/env python3
"""ALIFE to EVR-01C submitter evidence adapter (draft; not certification)."""
import argparse,hashlib,json,pathlib,sys
from datetime import datetime,timezone
from jsonschema import Draft202012Validator,FormatChecker
ROOT=pathlib.Path(__file__).resolve().parents[2]
EVR=ROOT/'EVR/EVR-01C_Review_Artifact_Schemas_v1/EVR-01C/schemas/evidence.v1.schema.json'
ALIFE=ROOT/'ALIFE/schemas/alife-evidence-record.schema.json'
def read(path):
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('duplicate key: '+k)
   d[k]=v
  return d
 return json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=pairs)
def validate(obj,path):
 errors=list(Draft202012Validator(read(path),format_checker=FormatChecker()).iter_errors(obj))
 if errors:raise ValueError('schema validation: '+'; '.join(x.message for x in errors))
def adapt(record,base,review_id,created_at):
 validate(record,ALIFE)
 if record['verification_status']=='PASS':raise ValueError('submitter cannot claim reviewer PASS')
 base=base.resolve(strict=True)
 files=[]
 for ref in record['evidence_refs']:
  parts=ref.split('|')
  if len(parts)!=3:raise ValueError('expected path|sha256:digest|size reference')
  name,digest,size=parts
  pp=pathlib.PurePosixPath(name)
  if not name or pp.is_absolute() or '..' in pp.parts or '\\' in name:raise ValueError('unsafe path')
  path=(base/name).resolve(strict=True)
  if not path.is_relative_to(base) or not path.is_file():raise ValueError('unsafe reference')
  data=path.read_bytes();actual=hashlib.sha256(data).hexdigest()
  if digest!='sha256:'+actual:raise ValueError('digest mismatch: '+name)
  if str(len(data))!=size:raise ValueError('size mismatch: '+name)
  files.append({'path':name,'digest':{'algorithm':'sha256','value':actual},'size_bytes':len(data)})
 if not files or len({x['path'] for x in files})!=len(files):raise ValueError('missing/duplicate reference')
 if record['artifact_digest'] not in ['sha256:'+x['digest']['value'] for x in files]:raise ValueError('candidate digest not bound to file')
 result={'artifact_type':'everarcade.evr.evidence','schema_version':'1.0.0-candidate.1',
 'artifact_id':'EVRART-ALIFE-EVIDENCE-001','review_id':review_id,'candidate_id':record['artifact_digest'],
 'created_at':created_at,'producer':{'name':'ALIFE draft adapter','type':'AUTOMATED_SYSTEM'},
 'evidence_class':'SUBMITTER','observation':'ALIFE submitter evidence only; no independent review or empirical validation',
 'reproduction':['Validate ALIFE schema','Resolve references and recompute SHA-256','Validate EVR-01C evidence schema'],
 'artifacts':files,'extensions':{'everarcade.alife':{'profile':record['profile'],'replay_mode':record['replay_mode'],
 'scientific_validation_status':record['scientific_validation_status']}}}
 validate(result,EVR);return result
def main():
 p=argparse.ArgumentParser();p.add_argument('record',type=pathlib.Path);p.add_argument('package',type=pathlib.Path)
 p.add_argument('--review-id',default='EVR-2026-ALIFE-DEMO');a=p.parse_args()
 try:print(json.dumps(adapt(read(a.record),a.package,a.review_id,datetime.now(timezone.utc).isoformat()),indent=2))
 except (ValueError,OSError,KeyError,TypeError) as ex:print('REJECT',ex,file=sys.stderr);return 1
 return 0
if __name__=='__main__':sys.exit(main())
