import pytest

from canonical_json import DuplicateKeyError, UnsupportedNumberError, dumps, loads


def test_key_order_and_unicode_are_deterministic():
    assert dumps({"é": 1, "a": [2, 1]}) == '{"a":[2,1],"é":1}'


def test_duplicate_keys_rejected():
    with pytest.raises(DuplicateKeyError):
        loads('{"a":1,"a":2}')


def test_floats_rejected():
    with pytest.raises(UnsupportedNumberError):
        loads('{"a":1.0}')
