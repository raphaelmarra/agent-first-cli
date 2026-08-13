import copy
import hashlib
import json

from .contracts import binding, operation
from .journal import Journal
from .transport import FormTransport, TransportFailure


def canonical_hash(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def argument(rule, name, fallback=None):
    return next((item["value"] for item in rule.get("args", []) if item["name"] == name), fallback)


def get_path(value, path):
    current = value
    for raw_part in path.split(".") if path else []:
        part = raw_part.removesuffix("[]")
        if isinstance(current, list):
            current = [item[part] for item in current]
        else:
            current = current[part]
    return current


def flatten(value):
    if isinstance(value, list):
        result = []
        for item in value:
            result.extend(flatten(item))
        return result
    return [value]


def input_value(context, ref):
    if ref is None:
        raise KeyError("literal binding has no source")
    if ref.startswith("input-"):
        return context["token"] if ref == context["token_ref"] else context["input"]
    if ref.startswith("state-"):
        return context[ref.removeprefix("state-").replace("-", "_")]
    return context[ref]


def invocation_form(contract, binding_ids, context):
    form = {}
    for binding_id in binding_ids:
        rule = binding(contract, binding_id)
        value = rule["literal"] if rule["from_ref"] is None else input_value(context, rule["from_ref"])
        path = argument(rule["transform"], "source_path")
        if path:
            value = get_path(value, path)
        if rule["transform"]["kind"] == "serialize_json":
            value = copy.deepcopy(value)
            for wrapper in argument(rule["transform"], "list_item_wrappers", []):
                value[wrapper["path"]] = [{wrapper["key"]: item} for item in value[wrapper["path"]]]
            for override in argument(rule["transform"], "overrides", []):
                parts = override["path"].rsplit(".", 1)
                parent, key = parts if len(parts) == 2 else ("", parts[0])
                target = get_path(value, parent)
                target[key] = override["literal"] if "literal" in override else context[override["from_state"]]
            value = json.dumps({argument(rule["transform"], "root_key"): value}, ensure_ascii=False, separators=(",", ":"))
        form[rule["destination"]["path"].split(".")[-1]] = value
    return form


def extract_binding(contract, binding_id, response):
    rule = binding(contract, binding_id)
    value = get_path(response, argument(rule["transform"], "source_path"))
    item_path = argument(rule["transform"], "item_path")
    if item_path:
        value = [get_path(item, item_path) for item in flatten(value)]
    kind = rule["transform"]["kind"]
    if kind == "integer":
        return int(flatten(value)[0])
    if kind == "object":
        return flatten(value)[0]
    if kind == "list":
        return flatten(value)
    return value


def signal_value(contract, signal_ref, response):
    signal = next(item for item in contract["runtime_types"]["signals"] if item["id"] == signal_ref)
    actual = get_path(response, signal["path"]) if signal["path"] else None
    expected = signal["expected"]
    values = flatten(actual)
    if signal["operator"] == "equals":
        return any(str(value) == str(expected) for value in values)
    if signal["operator"] == "exists":
        return actual is not None
    if signal["operator"] == "absent":
        return actual is None
    return False


def operation_ok(contract, op, response):
    return all(signal_value(contract, ref, response) for ref in op["response"]["success_signal_refs"])


def action_code(contract, action_ref):
    action = next(item for item in contract["runtime_types"]["actions"] if item["id"] == action_ref)
    return next((item["value"] for item in action["parameters"] if item["name"] == "code"), "API_ERROR")


def api_error(contract, op, response):
    for error_contract in op["response"]["error_contracts"]:
        if signal_value(contract, error_contract["signal_ref"], response):
            return action_code(contract, error_contract["action_ref"]), error_contract["id"]
    return action_code(contract, op["response"]["error_contracts"][0]["action_ref"]), "unclassified"


def envelope(run_id, outcome, state, **fields):
    return {"schema_version": "agent-first-output/0.1", "run_id": run_id, "task": "cadastrar-pedido", "outcome": outcome, "state": state, **fields}


class Engine:
    def __init__(self, contract, base_url, state_dir, token, run_id):
        self.contract = contract
        self.transport = FormTransport(base_url)
        self.token = token
        self.run_id = run_id
        self.journal = Journal(state_dir, run_id)
        self.steps = {item["kind"]: item for item in contract["workflow"]["steps"]}
        self.token_ref = next(item["id"] for item in contract["task"]["inputs"] if item["type"] == "environment-string")

    def context(self, business, **state):
        return {"input": business, "token": self.token, "token_ref": self.token_ref, **state}

    def call_step(self, step, context):
        op_ref = step["uses_ref"]
        if step["kind"] == "resolve":
            resolver = next(item for item in self.contract["api_model"]["resolvers"] if item["id"] == op_ref)
            op_ref = resolver["operation_ref"]
        op = operation(self.contract, op_ref)
        form = invocation_form(self.contract, step["input_binding_refs"], context)
        return op, self.transport.call(op["invocation"], form)

    def resolve(self, business):
        step = self.steps["resolve"]
        op, response = self.call_step(step, self.context(business))
        if not operation_ok(self.contract, op, response):
            return []
        matches = extract_binding(self.contract, step["output_binding_refs"][0], response)
        resolver = next(item for item in self.contract["api_model"]["resolvers"] if item["id"] == step["uses_ref"])
        fields = {field["id"]: field for candidate in self.contract["api_model"]["operations"] for field in candidate["request"]["fields"]}
        for key in resolver["blocking_keys"]:
            field_path = fields[key["field_ref"]]["path"].split(".")[-1]
            expected = business["cliente"][field_path]
            matches = [item for item in matches if str(item.get(field_path)) == str(expected)]
        return matches

    def plan(self, business, resolved):
        pivot = self.contract["workflow"]["pivot"]
        key = "af-" + canonical_hash(business)[:32]
        return {"command": self.contract["task"]["command"], "resolved": resolved, "input": business, "idempotency_key": key, "effects": pivot["intended_effect_refs"], "neutralizations": pivot["neutralized_effect_refs"]}

    def reconcile(self, business, key):
        step = self.steps["read"]
        op, response = self.call_step(step, self.context(business, idempotency_key=key))
        return extract_binding(self.contract, step["output_binding_refs"][0], response) if operation_ok(self.contract, op, response) else []

    def execute(self, business, yes=False, dry_run=False):
        completed = self.journal.last("completed")
        if completed:
            return completed["envelope"]
        matches = self.resolve(business)
        if len(matches) != 1:
            resolver = next(item for item in self.contract["api_model"]["resolvers"] if item["id"] == self.steps["resolve"]["uses_ref"])
            action_ref = self.steps["resolve"]["on_error_action_ref"] if not matches else resolver["ambiguity_action_ref"]
            gap = action_code(self.contract, action_ref)
            result = envelope(self.run_id, "blocked", "blocked", gaps=[gap], action_required="Resolve exactly one existing related resource.", writes=0)
            self.journal.append("blocked", envelope=result)
            return result
        plan = self.plan(business, matches[0])
        plan_hash = canonical_hash(plan)
        common = {"plan": plan, "plan_hash": plan_hash, "intended_effects": plan["effects"], "neutralized_effects": plan["neutralizations"], "writes": 0}
        if dry_run:
            return envelope(self.run_id, "dry_run", "dry_run", **common)
        if not yes:
            return envelope(self.run_id, "preview", "awaiting_confirmation", **common)
        write_step = self.steps["write"]
        prior_intent = self.journal.last("write_ahead")
        reconciled = self.reconcile(business, plan["idempotency_key"]) if prior_intent and prior_intent.get("plan_hash") == plan_hash else []
        if len(reconciled) == 1:
            state_value = reconciled[0]["id"]
        else:
            if len(reconciled) > 1:
                return envelope(self.run_id, "error", "incerto", error={"channel": "journal", "code": "RECONCILIATION_AMBIGUOUS", "kind": "unknown_commit", "retryable": False, "field": None, "expected": "at most one reconciled resource", "received": len(reconciled), "suggestion": "Resolve duplicates manually; do not retry the write."})
            if not prior_intent:
                self.journal.append("write_ahead", plan_hash=plan_hash, idempotency_key=plan["idempotency_key"])
            try:
                op, response = self.call_step(write_step, self.context(business, idempotency_key=plan["idempotency_key"]))
                self.journal.append("write_response", response=response)
            except TransportFailure as exc:
                self.journal.append("write_uncertain", detail=str(exc))
                reconciled = self.reconcile(business, plan["idempotency_key"])
                if len(reconciled) != 1:
                    return envelope(self.run_id, "error", "incerto", error={"channel": "transport", "code": "WRITE_OUTCOME_UNKNOWN", "kind": "unknown_commit", "retryable": False, "field": None, "expected": "one reconciled resource", "received": len(reconciled), "suggestion": "Reconcile manually; do not retry the write."})
                state_value = reconciled[0]["id"]
            else:
                if not operation_ok(self.contract, op, response):
                    stable, error_id = api_error(self.contract, op, response)
                    return envelope(self.run_id, "error", "failed", error={"channel": "response_body", "code": stable, "kind": "api_error", "retryable": False, "field": None, "expected": "documented success signals", "received": error_id, "suggestion": "Correct the request using the documented API error."})
                state_value = extract_binding(self.contract, write_step["output_binding_refs"][0], response)
        verify_step = self.steps["verify"]
        output_binding = binding(self.contract, write_step["output_binding_refs"][0])
        state_name = output_binding["destination"]["path"]
        verify_op, verified = self.call_step(verify_step, self.context(business, **{state_name: state_value}))
        if not operation_ok(self.contract, verify_op, verified):
            stable, error_id = api_error(self.contract, verify_op, verified)
            return envelope(self.run_id, "error", "failed", error={"channel": "response_body", "code": stable, "kind": "verification_failed", "retryable": False, "field": None, "expected": "documented success signals", "received": error_id, "suggestion": "Inspect the created resource before another write."})
        resource = extract_binding(self.contract, verify_step["output_binding_refs"][0], verified)
        result = envelope(self.run_id, "ok", "verified", plan_hash=plan_hash, data={"resource": resource}, warnings=[], next_steps=[])
        self.journal.append("completed", envelope=result)
        return result
