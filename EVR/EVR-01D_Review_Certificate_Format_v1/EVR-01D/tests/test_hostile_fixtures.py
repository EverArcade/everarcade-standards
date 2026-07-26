import json
import subprocess
import sys

from jsonschema import Draft202012Validator

from canonical_json import load
from validate_certificate import PACKAGE


def test_every_indexed_fixture_executes_shipped_validator():
    completed = subprocess.run(
        [sys.executable, str(PACKAGE / "tools" / "run_conformance.py")],
        capture_output=True, text=True, check=False,
    )
    output = json.loads(completed.stdout)
    assert completed.returncode == 0
    assert output["totals"]["executed"] == output["totals"]["discovered"]
    assert output["totals"]["unexpected_hostile_passes"] == 0
    assert output["totals"]["unexpected_valid_failures"] == 0


def test_cli_exit_codes_and_structured_result():
    validator = PACKAGE / "tools" / "validate_certificate.py"
    good = subprocess.run(
        [sys.executable, str(validator), str(PACKAGE / "fixtures" / "valid" / "pass.json")],
        capture_output=True, text=True, check=False,
    )
    bad = subprocess.run(
        [sys.executable, str(validator),
         str(PACKAGE / "fixtures" / "invalid" / "wrong-payload-digest.json")],
        capture_output=True, text=True, check=False,
    )
    assert good.returncode == 0
    assert bad.returncode != 0
    output = json.loads(good.stdout)
    Draft202012Validator(
        load(PACKAGE / "schema" / "evr-validation-result.v1.schema.json")
    ).validate(output)


def test_failure_taxonomy_is_exercised():
    index = load(PACKAGE / "conformance" / "fixture-index.json")
    observed = {item["expected"] for item in index["fixtures"]}
    normative = set(load(PACKAGE / "schema" / "evr-validation-result.v1.schema.json")
                    ["properties"]["code"]["enum"])
    assert normative - observed == {"INTERNAL_ERROR"}
