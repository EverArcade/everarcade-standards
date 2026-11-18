"""Offline candidate conformance tests. NOT_RUN in repository authoring."""
import hashlib
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def resolve_artifact(root, artifact_id, expected_digest):
    """Constrain references to the root and verify exact bytes."""
    root = root.resolve(strict=True)
    target = (root / artifact_id).resolve(strict=True)
    if not target.is_relative_to(root) or not target.is_file():
        raise ValueError("artifact escapes root or is not a file")
    actual = "sha256:" + hashlib.sha256(target.read_bytes()).hexdigest()
    if actual != expected_digest:
        raise ValueError("digest mismatch")
    return target

class CandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = read_json(ROOT / "schema/twin-envelope.schema.json")
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())

    def test_valid_synthetic(self):
        self.assertFalse(list(self.validator.iter_errors(read_json(ROOT / "fixtures/valid-store.json"))))

    def test_missing_owner_rejected(self):
        self.assertTrue(list(self.validator.iter_errors(read_json(ROOT / "fixtures/invalid-missing-owner.json"))))

    def test_digest_and_reference(self):
        root = ROOT / "fixtures"
        path = root / "valid-store.json"
        digest = "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(resolve_artifact(root, "valid-store.json", digest), path.resolve())
        with self.assertRaises(ValueError):
            resolve_artifact(root, "valid-store.json", "sha256:" + "0"*64)

    def test_traversal_rejected(self):
        with self.assertRaises((ValueError, FileNotFoundError)):
            resolve_artifact(ROOT / "fixtures", "../README.md", "sha256:" + "0"*64)

    def test_stale_as_live_not_accepted_by_claim_schema(self):
        candidate = read_json(ROOT / "fixtures/valid-store.json")
        candidate["evidence"]["claim_level"] = "live"
        self.assertTrue(list(self.validator.iter_errors(candidate)))

if __name__ == "__main__":
    unittest.main()
