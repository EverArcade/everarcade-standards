from pathlib import Path

from jsonschema import Draft202012Validator

from canonical_json import load
from validate_certificate import PACKAGE, _schema_validator


def test_all_schemas_are_draft_2020_12():
    paths = sorted((PACKAGE / "schema").glob("*.json"))
    assert len(paths) == 14
    for path in paths:
        Draft202012Validator.check_schema(load(path))


def test_all_valid_fixtures_resolve_and_validate():
    validator = _schema_validator()
    for path in sorted((PACKAGE / "fixtures" / "valid").glob("*.json")):
        assert not list(validator.iter_errors(load(path))), path
