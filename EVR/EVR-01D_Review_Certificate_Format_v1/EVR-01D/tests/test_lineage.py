import pytest

from canonical_json import load
from validate_certificate import PACKAGE
from validate_lineage import LineageError, validate_lineage


def test_terminal_states_are_reported():
    assert validate_lineage(load(PACKAGE / "fixtures" / "valid" / "revoked.json")) == "REVOKED"
    assert validate_lineage(load(PACKAGE / "fixtures" / "valid" / "superseded.json")) == "SUPERSEDED"


def test_cycle_rejected():
    registry = {
        "EVRCERT-A": {"payload": {"lineage": {"successor_certificate_id": "EVRCERT-B"}}},
        "EVRCERT-B": {"payload": {"lineage": {"successor_certificate_id": "EVRCERT-A"}}},
    }
    cert = load(PACKAGE / "fixtures" / "valid" / "pass.json")
    with pytest.raises(LineageError):
        validate_lineage(cert, registry)
