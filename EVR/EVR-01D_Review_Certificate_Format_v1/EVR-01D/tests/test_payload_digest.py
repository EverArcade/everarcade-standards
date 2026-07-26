from canonical_json import load
from compute_payload_digest import digest_payload
from validate_certificate import PACKAGE


def test_digest_is_recomputed_from_payload():
    cert = load(PACKAGE / "fixtures" / "valid" / "pass.json")
    assert digest_payload(cert["payload"]) == cert["payload_digest"]


def test_payload_change_changes_digest():
    cert = load(PACKAGE / "fixtures" / "valid" / "pass.json")
    original = digest_payload(cert["payload"])
    cert["payload"]["subject"]["subject_id"] = "changed"
    assert digest_payload(cert["payload"]) != original
