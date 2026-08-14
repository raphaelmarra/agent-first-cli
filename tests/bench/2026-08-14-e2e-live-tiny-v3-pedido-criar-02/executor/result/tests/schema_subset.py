from __future__ import annotations

from typing import Any


class SchemaViolation(AssertionError):
    pass


def validate(instance: Any, schema: dict[str, Any], root: dict[str, Any] | None = None, path: str = "$") -> None:
    root = root or schema
    if "$ref" in schema:
        target: Any = root
        for token in schema["$ref"].removeprefix("#/").split("/"):
            target = target[token.replace("~1", "/").replace("~0", "~")]
        validate(instance, target, root, path)
        return
    if "oneOf" in schema:
        successes = 0
        for option in schema["oneOf"]:
            try:
                validate(instance, option, root, path)
                successes += 1
            except SchemaViolation:
                pass
        if successes != 1:
            raise SchemaViolation(f"{path}: expected exactly one oneOf match, got {successes}")
        return
    if "const" in schema and instance != schema["const"]:
        raise SchemaViolation(f"{path}: const mismatch")
    if "enum" in schema and instance not in schema["enum"]:
        raise SchemaViolation(f"{path}: value not in enum")
    declared = schema.get("type")
    if declared is not None:
        allowed = declared if isinstance(declared, list) else [declared]
        if not any(_matches_type(instance, item) for item in allowed):
            raise SchemaViolation(f"{path}: type mismatch, expected {allowed}")
    if isinstance(instance, dict):
        required = set(schema.get("required", []))
        missing = required - set(instance)
        if missing:
            raise SchemaViolation(f"{path}: missing {sorted(missing)}")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            extra = set(instance) - set(properties)
            if extra:
                raise SchemaViolation(f"{path}: additional properties {sorted(extra)}")
        if len(instance) < schema.get("minProperties", 0):
            raise SchemaViolation(f"{path}: too few properties")
        for key, value in instance.items():
            if key in properties:
                validate(value, properties[key], root, f"{path}.{key}")
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            raise SchemaViolation(f"{path}: too few items")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                validate(item, item_schema, root, f"{path}[{index}]")
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            raise SchemaViolation(f"{path}: below minimum")
        if "maximum" in schema and instance > schema["maximum"]:
            raise SchemaViolation(f"{path}: above maximum")
    if isinstance(instance, str) and len(instance) < schema.get("minLength", 0):
        raise SchemaViolation(f"{path}: too short")


def _matches_type(value: Any, expected: str) -> bool:
    if expected == "null":
        return value is None
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return False
