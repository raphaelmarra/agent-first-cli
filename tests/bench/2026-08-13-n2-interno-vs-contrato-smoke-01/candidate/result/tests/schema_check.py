"""Small independent validator for the JSON-Schema subset used by this package."""

from __future__ import annotations

import re


class SchemaFailure(AssertionError):
    pass


def _resolve(root: dict, ref: str):
    if not ref.startswith("#/"):
        raise SchemaFailure(f"unsupported ref: {ref}")
    value = root
    for part in ref[2:].split("/"):
        value = value[part.replace("~1", "/").replace("~0", "~")]
    return value


def _type_ok(value, expected):
    mapping = {
        "object": lambda x: isinstance(x, dict),
        "array": lambda x: isinstance(x, list),
        "string": lambda x: isinstance(x, str),
        "integer": lambda x: isinstance(x, int) and not isinstance(x, bool),
        "number": lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
        "boolean": lambda x: isinstance(x, bool),
        "null": lambda x: x is None,
    }
    options = expected if isinstance(expected, list) else [expected]
    return any(mapping[name](value) for name in options)


def validate(instance, schema: dict, root: dict | None = None, path: str = "$"):
    root = root or schema
    if "$ref" in schema:
        validate(instance, _resolve(root, schema["$ref"]), root, path)
    if "allOf" in schema:
        for child in schema["allOf"]:
            validate(instance, child, root, path)
    if "oneOf" in schema:
        matches = 0
        errors = []
        for child in schema["oneOf"]:
            try:
                validate(instance, child, root, path)
                matches += 1
            except SchemaFailure as exc:
                errors.append(str(exc))
        if matches != 1:
            raise SchemaFailure(f"{path}: oneOf matched {matches}; {errors[:2]}")
    if "const" in schema and instance != schema["const"]:
        raise SchemaFailure(f"{path}: expected const {schema['const']!r}, got {instance!r}")
    if "enum" in schema and instance not in schema["enum"]:
        raise SchemaFailure(f"{path}: value not in enum")
    if "type" in schema and not _type_ok(instance, schema["type"]):
        raise SchemaFailure(f"{path}: wrong type")
    if isinstance(instance, dict):
        required = schema.get("required", [])
        missing = [key for key in required if key not in instance]
        if missing:
            raise SchemaFailure(f"{path}: missing {missing}")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            extra = set(instance) - set(properties)
            if extra:
                raise SchemaFailure(f"{path}: extra properties {sorted(extra)}")
        for key, child in properties.items():
            if key in instance:
                validate(instance[key], child, root, f"{path}.{key}")
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            raise SchemaFailure(f"{path}: too few items")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            raise SchemaFailure(f"{path}: too many items")
        if "items" in schema:
            for index, value in enumerate(instance):
                validate(value, schema["items"], root, f"{path}[{index}]")
        if schema.get("uniqueItems") and len({_freeze(value) for value in instance}) != len(instance):
            raise SchemaFailure(f"{path}: duplicate items")
    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            raise SchemaFailure(f"{path}: string too short")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            raise SchemaFailure(f"{path}: string too long")
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            raise SchemaFailure(f"{path}: pattern mismatch")
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            raise SchemaFailure(f"{path}: below minimum")
        if "maximum" in schema and instance > schema["maximum"]:
            raise SchemaFailure(f"{path}: above maximum")


def _freeze(value):
    if isinstance(value, dict):
        return tuple(sorted((key, _freeze(item)) for key, item in value.items()))
    if isinstance(value, list):
        return tuple(_freeze(item) for item in value)
    return value
