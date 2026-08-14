import subprocess
import sys

from validate_certificate import PACKAGE


def test_deterministic_issuance(tmp_path):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    command = [sys.executable, str(PACKAGE / "tools" / "issue_certificate.py"),
               "--deterministic-fixture", "--output"]
    subprocess.run(command + [str(first)], check=True)
    subprocess.run(command + [str(second)], check=True)
    assert first.read_bytes() == second.read_bytes()


def test_internal_error_boundary_is_structured(monkeypatch):
    import validate_certificate
    monkeypatch.setattr(validate_certificate, "_schema_validator",
                        lambda: (_ for _ in ()).throw(RuntimeError("controlled test")))
    output = validate_certificate.validate_bytes(
        (PACKAGE / "fixtures" / "valid" / "pass.json").read_bytes()
    )
    assert output["code"] == "INTERNAL_ERROR"
