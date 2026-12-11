"""Executable EVR result-evidence vectors. Run with python3 on this file."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def validate(path, expected_ids, expected_reason=None, expected_rows=None):
    """Reference decision for the synthetic vectors."""
    rows = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if not isinstance(rows, list):
        raise ValueError("Expected a result array")
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise ValueError("Invalid case ID")
        case_id = row["id"]
        if case_id not in expected_ids or case_id in seen:
            raise ValueError("Unexpected or duplicate case ID")
        seen.add(case_id)
        if row.get("pass") is not True:
            raise ValueError("Expected boolean pass=true")
        if expected_reason is not None and row.get("reason") != expected_reason:
            raise ValueError("Unexpected refusal reason")
        if expected_rows is not None:
            resumed = row.get("valid_resumed_rows")
            if type(resumed) is not int or resumed != expected_rows:
                raise ValueError("Unexpected resumed row count")
    if seen != expected_ids:
        raise ValueError("Incomplete case set")


class ResultEvidenceCorpus(unittest.TestCase):
    def test_result_evidence_vectors(self):
        for stage, count in (("T1", 10), ("T2", 7), ("T3", 2)):
            expected_ids = {f"case-{number}" for number in range(count)}
            rows = [{"id": case, "pass": True} for case in sorted(expected_ids)]
            reason = "EXPECTED_CONFLICT" if stage == "T3" else None
            resumed = 500 if stage == "T3" else None
            if stage == "T3":
                for row in rows:
                    row.update(reason=reason, valid_resumed_rows=resumed)
            first, *rest = rows
            cases = {
                "complete": rows,
                "missing-file": None,
                "empty-array": [],
                "missing-case": rest,
                "duplicate-case": [first, first, *rest[1:]],
                "unexpected-case": [dict(first, id="unexpected"), *rest],
                "malformed": "[",
                "duplicate-field": json.dumps(rows).replace(
                    '"pass": true', '"pass": false, "pass": true', 1
                ),
                "failed": [{**first, "pass": False}, *rest],
                "nonboolean": [{**first, "pass": 1}, *rest],
                "missing-pass": [{k: v for k, v in first.items() if k != "pass"}, *rest],
            }
            if stage == "T3":
                cases["wrong-refusal"] = [dict(first, reason="UNRELATED"), *rest]
                cases["wrong-row-count"] = [dict(first, valid_resumed_rows=499), *rest]
            for name, document in cases.items():
                with self.subTest(case=f"EVR-RESULT-{stage}-{name}"), TemporaryDirectory() as tmp:
                    path = Path(tmp) / "results.json"
                    if document is not None:
                        path.write_text(
                            document if isinstance(document, str) else json.dumps(document),
                            encoding="utf-8",
                        )
                    if name == "complete":
                        validate(path, expected_ids, reason, resumed)
                    else:
                        with self.assertRaises((OSError, ValueError)):
                            validate(path, expected_ids, reason, resumed)


if __name__ == "__main__":
    unittest.main()
