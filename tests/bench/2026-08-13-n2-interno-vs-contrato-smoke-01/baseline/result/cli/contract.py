from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


class ContractError(ValueError):
    """Raised when a contract or schema violates an executable invariant."""


def _scalar(text: str) -> Any:
    text = text.strip()
    if text == "!!seq":
        return []
    if text == "!!map":
        return {}
    if text == "null" or text == "~":
        return None
    if text == "true":
        return True
    if text == "false":
        return False
    if text.startswith('"'):
        return json.loads(text)
    if re.fullmatch(r"-?(0|[1-9][0-9]*)", text):
        return int(text)
    if re.fullmatch(r"-?(0|[1-9][0-9]*)\.[0-9]+", text):
        return float(text)
    return text


def _split_pair(text: str) -> tuple[str, str]:
    if ":" not in text:
        raise ContractError(f"expected mapping entry, got {text!r}")
    key, value = text.split(":", 1)
    key = key.strip()
    if not key:
        raise ContractError("empty YAML key")
    return key, value.strip()


def load_yaml(text: str) -> Any:
    """Parse the conservative YAML block subset used by the contract.

    The parser intentionally rejects anchors, aliases, directives, tabs and flow
    collections. This keeps runtime parsing dependency-free and deterministic.
    """

    prepared: list[tuple[int, str, int]] = []
    for number, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if "\t" in raw:
            raise ContractError(f"tabs are forbidden in YAML (line {number})")
        indent = len(raw) - len(raw.lstrip(" "))
        if indent % 2:
            raise ContractError(f"indentation must use two-space levels (line {number})")
        content = raw[indent:]
        if content.startswith(("&", "*", "%", "---", "...")):
            raise ContractError(f"unsupported YAML feature (line {number})")
        prepared.append((indent, content, number))
    if not prepared:
        raise ContractError("empty YAML document")

    def parse_block(index: int, indent: int) -> tuple[Any, int]:
        if index >= len(prepared) or prepared[index][0] != indent:
            raise ContractError("invalid YAML nesting")
        if prepared[index][1].startswith("- ") or prepared[index][1] == "-":
            return parse_sequence(index, indent)
        return parse_mapping(index, indent)

    def parse_mapping(index: int, indent: int) -> tuple[dict[str, Any], int]:
        result: dict[str, Any] = {}
        while index < len(prepared):
            current_indent, content, number = prepared[index]
            if current_indent < indent:
                break
            if current_indent > indent:
                raise ContractError(f"unexpected indentation on line {number}")
            if content.startswith("- ") or content == "-":
                break
            key, raw_value = _split_pair(content)
            if key in result:
                raise ContractError(f"duplicate YAML key {key!r} on line {number}")
            index += 1
            if raw_value:
                if raw_value.startswith(("[", "{")):
                    raise ContractError(f"flow collections are forbidden on line {number}")
                result[key] = _scalar(raw_value)
            elif index < len(prepared) and prepared[index][0] > indent:
                if prepared[index][0] != indent + 2:
                    raise ContractError(f"invalid child indentation after line {number}")
                result[key], index = parse_block(index, indent + 2)
            else:
                result[key] = None
        return result, index

    def parse_sequence(index: int, indent: int) -> tuple[list[Any], int]:
        result: list[Any] = []
        while index < len(prepared):
            current_indent, content, number = prepared[index]
            if current_indent < indent:
                break
            if current_indent != indent or not (content.startswith("- ") or content == "-"):
                break
            rest = content[1:].strip()
            index += 1
            if not rest:
                if index >= len(prepared) or prepared[index][0] != indent + 2:
                    raise ContractError(f"sequence item has no value on line {number}")
                value, index = parse_block(index, indent + 2)
                result.append(value)
                continue
            if rest.startswith(("[", "{")):
                raise ContractError(f"flow collections are forbidden on line {number}")
            if rest.startswith('"') or ":" not in rest:
                result.append(_scalar(rest))
                continue
            key, raw_value = _split_pair(rest)
            item: dict[str, Any] = {}
            if raw_value:
                item[key] = _scalar(raw_value)
            else:
                if index < len(prepared) and prepared[index][0] == indent + 4:
                    item[key], index = parse_block(index, indent + 4)
                else:
                    item[key] = None
            if index < len(prepared) and prepared[index][0] == indent + 2:
                extra, index = parse_mapping(index, indent + 2)
                overlap = set(item).intersection(extra)
                if overlap:
                    raise ContractError(f"duplicate YAML key in sequence item: {sorted(overlap)}")
                item.update(extra)
            result.append(item)
        return result, index

    value, final_index = parse_block(0, prepared[0][0])
    if final_index != len(prepared):
        _, _, number = prepared[final_index]
        raise ContractError(f"unparsed YAML content at line {number}")
    return value


def _quote(value: Any) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return json.dumps(value, allow_nan=False)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    raise ContractError(f"cannot render scalar of type {type(value).__name__}")


def dump_yaml(value: Any) -> str:
    """Render data as deterministic block-style YAML without flow collections."""

    lines: list[str] = []

    def emit_mapping(mapping: dict[str, Any], indent: int) -> None:
        prefix = " " * indent
        for key, item in mapping.items():
            if isinstance(item, dict):
                if item:
                    lines.append(f"{prefix}{key}:")
                    emit_mapping(item, indent + 2)
                else:
                    lines.append(f"{prefix}{key}: !!map")
            elif isinstance(item, list):
                if item:
                    lines.append(f"{prefix}{key}:")
                    emit_sequence(item, indent + 2)
                else:
                    lines.append(f"{prefix}{key}: !!seq")
            else:
                lines.append(f"{prefix}{key}: {_quote(item)}")

    def emit_sequence(sequence: list[Any], indent: int) -> None:
        prefix = " " * indent
        for item in sequence:
            if isinstance(item, dict):
                if not item:
                    lines.append(f"{prefix}- !!map")
                    continue
                first_key = next(iter(item))
                first_value = item[first_key]
                if isinstance(first_value, (dict, list)):
                    lines.append(f"{prefix}- {first_key}:")
                    if isinstance(first_value, dict):
                        emit_mapping(first_value, indent + 4)
                    elif first_value:
                        emit_sequence(first_value, indent + 4)
                    else:
                        lines[-1] += " !!seq"
                else:
                    lines.append(f"{prefix}- {first_key}: {_quote(first_value)}")
                emit_mapping(dict(list(item.items())[1:]), indent + 2)
            elif isinstance(item, list):
                if not item:
                    lines.append(f"{prefix}- !!seq")
                else:
                    lines.append(f"{prefix}-")
                    emit_sequence(item, indent + 2)
            else:
                lines.append(f"{prefix}- {_quote(item)}")

    if not isinstance(value, dict):
        raise ContractError("contract root must be a mapping")
    emit_mapping(value, 0)
    return "\n".join(lines) + "\n"


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def load_contract(path: str | Path) -> dict[str, Any]:
    parsed = load_yaml(Path(path).read_text(encoding="utf-8"))
    if not isinstance(parsed, dict):
        raise ContractError("contract root must be an object")
    return parsed


def _json_type_matches(value: Any, expected: str) -> bool:
    if expected == "null":
        return value is None
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "string":
        return isinstance(value, str)
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    return False


def _resolve_schema_ref(root: dict[str, Any], reference: str) -> dict[str, Any]:
    if not reference.startswith("#/"):
        raise ContractError(f"only local JSON Schema refs are supported: {reference}")
    current: Any = root
    for raw in reference[2:].split("/"):
        token = raw.replace("~1", "/").replace("~0", "~")
        current = current[token]
    if not isinstance(current, dict):
        raise ContractError(f"schema ref does not target an object: {reference}")
    return current


def _schema_errors(instance: Any, schema: dict[str, Any], root: dict[str, Any], path: str) -> list[str]:
    errors: list[str] = []
    if "$ref" in schema:
        return _schema_errors(instance, _resolve_schema_ref(root, schema["$ref"]), root, path)
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value {instance!r} not in enum")
    expected_types = schema.get("type")
    if expected_types is not None:
        if isinstance(expected_types, str):
            expected_types = [expected_types]
        if not any(_json_type_matches(instance, kind) for kind in expected_types):
            errors.append(f"{path}: expected type {expected_types}, got {type(instance).__name__}")
            return errors
    if isinstance(instance, dict):
        required = schema.get("required", [])
        for key in required:
            if key not in instance:
                errors.append(f"{path}: missing required property {key!r}")
        properties = schema.get("properties", {})
        for key, value in instance.items():
            if key in properties:
                errors.extend(_schema_errors(value, properties[key], root, f"{path}.{key}"))
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected property {key!r}")
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{path}: expected at least {schema['minItems']} items")
        if schema.get("uniqueItems"):
            encoded = [canonical_json(item) for item in instance]
            if len(encoded) != len(set(encoded)):
                errors.append(f"{path}: array items are not unique")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                errors.extend(_schema_errors(item, item_schema, root, f"{path}[{index}]"))
    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{path}: string shorter than minLength")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{path}: string longer than maxLength")
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{path}: string does not match pattern")
        if schema.get("format") == "uri":
            parsed = urlparse(instance)
            if not parsed.scheme or not parsed.netloc:
                errors.append(f"{path}: invalid URI")
        if schema.get("format") == "date" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", instance) is None:
            errors.append(f"{path}: invalid date")
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: number below minimum")
    for subschema in schema.get("allOf", []):
        errors.extend(_schema_errors(instance, subschema, root, path))
    if "anyOf" in schema:
        if not any(not _schema_errors(instance, branch, root, path) for branch in schema["anyOf"]):
            errors.append(f"{path}: no anyOf branch matched")
    if "oneOf" in schema:
        matches = sum(not _schema_errors(instance, branch, root, path) for branch in schema["oneOf"])
        if matches != 1:
            errors.append(f"{path}: expected exactly one oneOf branch, got {matches}")
    if "not" in schema and not _schema_errors(instance, schema["not"], root, path):
        errors.append(f"{path}: forbidden schema matched")
    if "if" in schema:
        branch = "then" if not _schema_errors(instance, schema["if"], root, path) else "else"
        if branch in schema:
            errors.extend(_schema_errors(instance, schema[branch], root, path))
    return errors


def validate_json_schema_instance(instance: Any, schema: dict[str, Any]) -> None:
    errors = _schema_errors(instance, schema, schema, "$")
    if errors:
        raise ContractError("JSON Schema validation failed:\n- " + "\n- ".join(errors[:50]))


_RUNTIME_PREFIXES = ("input.", "env.", "state.", "response.", "resolver.", "output.", "length:", "max_length:")


def validate_contract(contract: dict[str, Any]) -> dict[str, Any]:
    ids: dict[str, str] = {}
    refs: list[tuple[str, str]] = []

    def walk(value: Any, path: str = "$") -> None:
        if isinstance(value, dict):
            identifier = value.get("id")
            if isinstance(identifier, str):
                if identifier in ids:
                    raise ContractError(f"duplicate global id {identifier!r}: {ids[identifier]} and {path}")
                ids[identifier] = path
            for key, item in value.items():
                child = f"{path}.{key}"
                if key not in {"from_ref", "output_schema_ref"}:
                    if key.endswith("_ref") and isinstance(item, str):
                        refs.append((item, child))
                    elif key.endswith("_refs") and isinstance(item, list):
                        refs.extend((ref, f"{child}[{index}]") for index, ref in enumerate(item) if isinstance(ref, str))
                walk(item, child)
        elif isinstance(value, list):
            for index, item in enumerate(value):
                walk(item, f"{path}[{index}]")

    walk(contract)
    unresolved: list[str] = []
    for reference, path in refs:
        if reference in ids or reference.startswith(_RUNTIME_PREFIXES) or reference.startswith("https://"):
            continue
        unresolved.append(f"{path} -> {reference}")
    if unresolved:
        raise ContractError("unresolved refs:\n- " + "\n- ".join(unresolved))

    coverage = contract["validation"]["coverage"]
    equality_pairs = [
        ("task_needs", "modeled_or_gapped_task_needs"),
        ("documented_error_signals", "modeled_error_signals"),
        ("documented_default_effect_refs", "modeled_default_effect_refs"),
        ("pagination_contract_refs", "complete_or_gapped_pagination_refs"),
    ]
    for left, right in equality_pairs:
        if set(coverage[left]) != set(coverage[right]):
            raise ContractError(f"coverage set mismatch: {left} != {right}")
    saturation = contract["validation"]["saturation"]
    excluded = {row["ref"] for row in saturation["justified_exclusions"]}
    if set(saturation["discovered_relevant_refs"]) != set(saturation["inspected_refs"]).union(excluded):
        raise ContractError("saturation frontier equality failed")
    relevant = set(saturation["relevant_source_refs"])
    if relevant != set(saturation["pass_1_source_refs"]) or relevant != set(saturation["pass_2_source_refs"]):
        raise ContractError("saturation pass source sets differ")
    if saturation["pass_1_material_changes"] or saturation["pass_2_material_changes"]:
        raise ContractError("final saturation passes must have zero material changes")

    state_ids = {row["id"] for row in contract["workflow"]["fsm"]["states"]}
    if contract["workflow"]["fsm"]["initial"] not in state_ids:
        raise ContractError("FSM initial state is unresolved")
    for transition in contract["workflow"]["fsm"]["transitions"]:
        if transition["from"] not in state_ids or transition["to"] not in state_ids:
            raise ContractError("FSM transition has unresolved state")

    for operation in contract["api_model"]["operations"]:
        pagination = operation["response"]["pagination"]
        if pagination["mode"] != "none":
            if not pagination["request_binding_refs"] or len(pagination["response_field_refs"]) < 2:
                raise ContractError(f"incomplete pagination contract for {operation['id']}")
            if not pagination["has_next_predicate_ref"]:
                raise ContractError(f"pagination lacks has-next predicate for {operation['id']}")

    forbidden = ("<task", "<source", "<operation", "<field", "<ref", "TODO", "TBD")
    serialized = canonical_json(contract)
    found = [token for token in forbidden if token in serialized]
    if found:
        raise ContractError(f"forbidden placeholders: {found}")
    return {"errors": [], "id_count": len(ids), "resolved_ref_count": len(refs)}
