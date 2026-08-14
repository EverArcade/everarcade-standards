import copy

import pytest

from canonical_json import load
from compute_artifact_root import ManifestError, compute_root
from validate_certificate import PACKAGE


def test_root_recomputed_from_entries():
    cert = load(PACKAGE / "fixtures" / "valid" / "pass.json")
    manifest = cert["payload"]["artifact_manifest"]
    assert compute_root(manifest) == manifest["artifact_root"]["value"]


def test_duplicate_path_rejected():
    cert = load(PACKAGE / "fixtures" / "valid" / "pass.json")
    manifest = copy.deepcopy(cert["payload"]["artifact_manifest"])
    manifest["entries"][1]["path"] = manifest["entries"][0]["path"]
    with pytest.raises(ManifestError):
        compute_root(manifest)
