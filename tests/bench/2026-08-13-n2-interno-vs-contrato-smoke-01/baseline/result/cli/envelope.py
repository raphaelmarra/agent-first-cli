from __future__ import annotations

from typing import Any

from .contract import validate_json_schema_instance


def validate_envelope(envelope: dict[str, Any], schema: dict[str, Any]) -> dict[str, Any]:
    validate_json_schema_instance(envelope, schema)
    return envelope
