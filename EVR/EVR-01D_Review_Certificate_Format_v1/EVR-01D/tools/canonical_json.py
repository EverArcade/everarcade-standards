#!/usr/bin/env python3
"""EVR-CANONICAL-JSON-v1 encoding and strict JSON loading."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class DuplicateKeyError(ValueError):
    pass


class UnsupportedNumberError(ValueError):
    pass


def _pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError(key)
        result[key] = value
    return result


def _reject_float(value: str) -> None:
    raise UnsupportedNumberError(value)


def loads(raw: bytes | str) -> Any:
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8", "strict")
    return json.loads(
        raw,
        object_pairs_hook=_pairs,
        parse_float=_reject_float,
        parse_constant=_reject_float,
    )


def load(path: str | Path) -> Any:
    return loads(Path(path).read_bytes())


def dumps(value: Any) -> str:
    return json.dumps(
        value,
        ensure_ascii=False,
        allow_nan=False,
        sort_keys=True,
        separators=(",", ":"),
    )


def canonical_bytes(value: Any) -> bytes:
    return dumps(value).encode("utf-8")
