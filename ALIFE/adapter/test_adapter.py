import hashlib,json,pathlib,tempfile,unittest
from adapter import adapt,read
class AdapterTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.base=pathlib.Path(self.tmp.name)
  data=b'{"experiment":"synthetic"}';(self.base/'experiment.json').write_bytes(data)
  self.digest='sha256:'+hashlib.sha256(data).hexdigest()
  self.record={'schema_version':'0.1.0-draft','artifact_digest':self.digest,'model_digest':'sha256:'+'b'*64,'profile':'ALIFE-06','replay_mode':'recorded_trace','verification_status':'NOT_TESTED','scientific_validation_status':'NOT_TESTED','evidence_refs':['experiment.json|'+self.digest+'|'+str(len(data))]}
 def tearDown(self):self.tmp.cleanup()
 def go(self):return adapt(self.record,self.base,'EVR-2026-ALIFE-DEMO','2026-11-18T15:00:00Z')
 def test_valid_actual_evr_schema(self):self.assertEqual(self.go()['evidence_class'],'SUBMITTER')
 def test_digest_tampering(self):
  (self.base/'experiment.json').write_text('tampered')
  with self.assertRaisesRegex(ValueError,'digest mismatch'):self.go()
 def test_missing_file(self):
  self.record['evidence_refs'][0]=self.record['evidence_refs'][0].replace('experiment.json','missing.json')
  with self.assertRaises(OSError):self.go()
 def test_path_traversal(self):
  self.record['evidence_refs'][0]=self.record['evidence_refs'][0].replace('experiment.json','../experiment.json')
  with self.assertRaisesRegex(ValueError,'unsafe'):self.go()
 def test_unbound_candidate(self):
  self.record['artifact_digest']='sha256:'+'c'*64
  with self.assertRaisesRegex(ValueError,'not bound'):self.go()
 def test_no_reviewer_pass(self):
  self.record['verification_status']='PASS'
  with self.assertRaisesRegex(ValueError,'reviewer PASS'):self.go()
 def test_schema_failure(self):
  del self.record['model_digest']
  with self.assertRaisesRegex(ValueError,'schema validation'):self.go()
 def test_duplicate_keys(self):
  p=self.base/'bad.json';p.write_text('{"x":1,"x":2}')
  with self.assertRaisesRegex(ValueError,'duplicate key'):read(p)
if __name__=='__main__':unittest.main()
