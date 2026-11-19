import copy
import json
from pathlib import Path
import tempfile
import unittest
from check import check

ROOT = Path(__file__).resolve().parents[1]

class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.base = json.loads((ROOT / "fixtures/synthetic-positive.json").read_text())

    def evaluate(self, record):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "record.json"
            path.write_text(json.dumps(record))
            return check(path)

    def test_positive_synthetic(self):
        self.assertEqual(self.evaluate(self.base), [])

    def test_missing_required_fixtures(self):
        for number in range(1, 11):
            with self.subTest(number=number):
                record = copy.deepcopy(self.base)
                if number == 6:
                    record["cross_platform_claim"] = True
                if number == 10:
                    record["performance_claim"] = True
                fid = f"F{number:02d}"
                record["invariant_checks"] = [c for c in record["invariant_checks"] if c["id"] != fid]
                self.assertTrue(self.evaluate(record))

    def test_missing_evidence(self):
        record = copy.deepcopy(self.base)
        record["invariant_checks"][0]["evidence_ref"] = ""
        self.assertTrue(self.evaluate(record))

    def test_unapproved_exception(self):
        record = copy.deepcopy(self.base)
        record["exceptions"] = [{"rule_id":"ENG-003","rationale":"synthetic","approval_ref":""}]
        self.assertTrue(self.evaluate(record))

    def test_pending_review(self):
        record = copy.deepcopy(self.base)
        record["reviewer_disposition"] = "PENDING"
        self.assertTrue(self.evaluate(record))

    def test_bad_digest(self):
        record = copy.deepcopy(self.base)
        record["artifact_digests"] = [{"path":"missing.txt","sha256":"0"*64}]
        self.assertTrue(self.evaluate(record))

    def test_evr01a_link_requires_schema(self):
        record = copy.deepcopy(self.base)
        record["evr01a_record_path"] = "record.json"
        self.assertTrue(self.evaluate(record))

if __name__ == "__main__":
    unittest.main()
