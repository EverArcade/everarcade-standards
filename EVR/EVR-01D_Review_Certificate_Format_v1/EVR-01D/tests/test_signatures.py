import copy

import pytest

from canonical_json import load
from validate_certificate import KEYS, PACKAGE
from verify_certificate_signature import SignatureError, verify_signatures


def test_every_advertised_role_is_cryptographically_verified():
    cert = load(PACKAGE / "fixtures" / "valid" / "complete-stack.json")
    roles = {item["role"] for item in verify_signatures(cert, KEYS)}
    assert roles == {"REVIEWER", "REVIEW_ORGANIZATION", "RELEASE_AUTHORITY"}


def test_tampered_signature_rejected():
    cert = load(PACKAGE / "fixtures" / "valid" / "pass.json")
    cert["signatures"][0]["signature"] = "A" * 86 + "=="
    with pytest.raises(SignatureError):
        verify_signatures(cert, KEYS)
