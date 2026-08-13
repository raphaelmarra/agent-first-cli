import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator


ROOT = Path(__file__).parents[1]


def load_contract():
    contract_path = ROOT / "contracts" / "agent-first.yaml"
    schema_path = ROOT / "contracts" / "agent-first.schema.json"
    contract = yaml.safe_load(contract_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(contract)
    return contract


def validate_envelope(value):
    schema = json.loads((ROOT / "contracts" / "envelope.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(value)


def operation(contract, operation_id):
    return next(item for item in contract["api_model"]["operations"] if item["id"] == operation_id)


def binding(contract, binding_id):
    return next(item for item in contract["runtime_types"]["bindings"] if item["id"] == binding_id)
