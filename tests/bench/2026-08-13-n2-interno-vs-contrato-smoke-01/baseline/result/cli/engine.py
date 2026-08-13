from __future__ import annotations

import copy
import hashlib
import json
from decimal import Decimal, InvalidOperation
from typing import Any, Callable, Mapping

from .contract import ContractError, canonical_json, validate_contract
from .envelope import validate_envelope
from .journal import Journal, JournalError
from .transport import TransportFailure, TransportResponse, UrllibTransport


MISSING = object()


class RuntimeFailure(RuntimeError):
    def __init__(
        self,
        channel: str,
        code: str,
        kind: str,
        retryable: bool,
        field: str | None,
        expected: Any,
        received: Any,
        suggestion: str,
        *,
        state: str = "failed",
    ):
        super().__init__(code)
        self.channel = channel
        self.code = code
        self.kind = kind
        self.retryable = retryable
        self.field = field
        self.expected = expected
        self.received = received
        self.suggestion = suggestion
        self.state = state


def _tokens(path: str) -> list[str | int]:
    tokens: list[str | int] = []
    for part in path.split(".") if path else []:
        match = __import__("re").fullmatch(r"([^\[]+)(?:\[(\d+|\*)\])?", part)
        if not match:
            raise ContractError(f"invalid runtime path: {path}")
        tokens.append(match.group(1))
        if match.group(2) == "*":
            tokens.append("*")
        elif match.group(2) is not None:
            tokens.append(int(match.group(2)))
    return tokens


def get_path(root: Any, path: str, default: Any = MISSING) -> Any:
    values = [root]
    wildcard = False
    for token in _tokens(path):
        next_values: list[Any] = []
        if token == "*":
            wildcard = True
            for value in values:
                if not isinstance(value, list):
                    if default is not MISSING:
                        return default
                    raise KeyError(path)
                next_values.extend(value)
        else:
            for value in values:
                try:
                    if isinstance(token, int):
                        next_values.append(value[token])
                    else:
                        next_values.append(value[token])
                except (KeyError, IndexError, TypeError):
                    if default is not MISSING:
                        return default
                    raise KeyError(path) from None
        values = next_values
    if wildcard:
        return values
    if not values:
        if default is not MISSING:
            return default
        raise KeyError(path)
    return values[0]


def set_path(root: dict[str, Any], path: str, value: Any) -> None:
    tokens = _tokens(path)
    if not tokens or any(token == "*" or isinstance(token, int) for token in tokens):
        raise ContractError(f"destination path must be a concrete object path: {path}")
    current = root
    for token in tokens[:-1]:
        assert isinstance(token, str)
        next_value = current.setdefault(token, {})
        if not isinstance(next_value, dict):
            raise ContractError(f"destination path collides with scalar: {path}")
        current = next_value
    current[tokens[-1]] = value


def _digits(value: Any) -> str:
    return "".join(character for character in str(value) if character.isdigit())


def _safe_value(value: Any) -> Any:
    if value is MISSING:
        return None
    if isinstance(value, Decimal):
        return str(value)
    return value


class AgentFirstEngine:
    """Small interpreter: API/task decisions are loaded from the contract."""

    def __init__(
        self,
        contract: dict[str, Any],
        envelope_schema: dict[str, Any],
        *,
        transport: Any | None = None,
        environment: Mapping[str, str] | None = None,
        timeout: float = 5.0,
    ):
        validate_contract(contract)
        self.contract = contract
        self.envelope_schema = envelope_schema
        self.transport = transport or UrllibTransport()
        self.environment = dict(environment or {})
        self.timeout = timeout
        self.bindings = {row["id"]: row for row in contract["runtime_types"]["bindings"]}
        self.signals = {row["id"]: row for row in contract["runtime_types"]["signals"]}
        self.predicates = {row["id"]: row for row in contract["runtime_types"]["predicates"]}
        self.actions = {row["id"]: row for row in contract["runtime_types"]["actions"]}
        self.operations = {row["id"]: row for row in contract["api_model"]["operations"]}
        self.resolvers = {row["id"]: row for row in contract["api_model"]["resolvers"]}

    def _action_parameters(self, action_ref: str) -> dict[str, Any]:
        return {row["name"]: row["value"] for row in self.actions[action_ref]["parameters"]}

    def _transport_action(self, kind: str) -> dict[str, Any] | None:
        for action in self.actions.values():
            params = self._action_parameters(action["id"])
            if params.get("transport_kind") == kind:
                return action
            target = action["target_ref"]
            if target is not None and self.signals.get(target, {}).get("channel") == "transport":
                if self.signals[target]["path"] == kind:
                    return action
        return None

    def _common(self, run_id: str, outcome: str, state: str) -> dict[str, Any]:
        return {
            "schema_version": "agent-first-envelope/1",
            "run_id": run_id,
            "task": self.contract["task"]["id"],
            "outcome": outcome,
            "state": state,
        }

    def _emit(self, envelope: dict[str, Any]) -> dict[str, Any]:
        return validate_envelope(envelope, self.envelope_schema)

    def _error(self, run_id: str, failure: RuntimeFailure, writes: int) -> dict[str, Any]:
        envelope = self._common(run_id, "error", failure.state)
        envelope["writes"] = writes
        envelope["error"] = {
            "channel": failure.channel,
            "code": failure.code,
            "kind": failure.kind,
            "retryable": failure.retryable,
            "field": failure.field,
            "expected": _safe_value(failure.expected),
            "received": _safe_value(failure.received),
            "suggestion": failure.suggestion,
        }
        return self._emit(envelope)

    @staticmethod
    def _args(binding: dict[str, Any]) -> dict[str, Any]:
        return {row["name"]: row["value"] for row in binding["transform"]["args"]}

    def _resolve(self, reference: str, context: dict[str, Any], default: Any = MISSING) -> Any:
        if reference.startswith("length:"):
            value = self._resolve(reference.split(":", 1)[1], context, default)
            return len(value) if value is not MISSING else value
        if reference.startswith("max_length:"):
            value = self._resolve(reference.split(":", 1)[1], context, default)
            if value is MISSING:
                return value
            return max((len(str(item)) for item in value), default=0)
        head, _, tail = reference.partition(".")
        roots = {
            "input": context.get("input", MISSING),
            "env": context.get("env", MISSING),
            "state": context.get("state", MISSING),
            "response": context.get("response", MISSING),
            "resolver": context.get("resolver", MISSING),
            "output": context.get("output", MISSING),
        }
        root = roots.get(head, MISSING)
        if root is MISSING:
            if default is not MISSING:
                return default
            raise KeyError(reference)
        if not tail:
            return root
        return get_path(root, tail, default)

    def _transform(self, value: Any, binding: dict[str, Any]) -> Any:
        kind = binding["transform"]["kind"]
        args = self._args(binding)
        if kind == "identity":
            return copy.deepcopy(value)
        if kind == "string":
            result = str(value)
            return result.strip() if args.get("strip") else result
        if kind == "integer":
            result = int(value)
            if "minimum" in args and result < args["minimum"]:
                raise ValueError("below minimum")
            return result
        if kind == "decimal":
            return Decimal(str(value))
        if kind == "object":
            if not isinstance(value, dict):
                raise ValueError("expected object")
            return copy.deepcopy(value)
        if kind == "list":
            if not isinstance(value, list):
                raise ValueError("expected list")
            if "wrap_key" in args:
                return [{args["wrap_key"]: copy.deepcopy(item)} for item in value]
            return copy.deepcopy(value)
        if kind == "serialize_json":
            document: Any = copy.deepcopy(value)
            if "wrap_key" in args:
                document = {args["wrap_key"]: document}
            return json.dumps(document, ensure_ascii=bool(args.get("ensure_ascii", False)), separators=(",", ":"))
        if kind == "url_encode":
            return __import__("urllib.parse").parse.quote_plus(str(value))
        if kind == "date":
            return str(value)
        raise ContractError(f"unsupported transform kind: {kind}")

    def _binding_value(self, binding_id: str, context: dict[str, Any]) -> Any:
        binding = self.bindings[binding_id]
        value = binding["literal"] if binding["from_ref"] is None else self._resolve(binding["from_ref"], context)
        return self._transform(value, binding)

    def _apply_binding(self, binding_id: str, context: dict[str, Any], *, source: Any = MISSING) -> Any:
        binding = self.bindings[binding_id]
        if source is MISSING:
            value = self._binding_value(binding_id, context)
        else:
            local = dict(context)
            local["response"] = source
            value = self._binding_value(binding_id, local)
        location = binding["destination"]["location"]
        if location in {"state", "output"}:
            destination = context.setdefault(location, {})
            set_path(destination, binding["destination"]["path"], value)
        return value

    def _validate_input(self, context: dict[str, Any]) -> None:
        binding_by_input: dict[str, dict[str, Any]] = {}
        for binding in self.bindings.values():
            task_input_ref = self._args(binding).get("task_input_ref")
            if isinstance(task_input_ref, str):
                binding_by_input[task_input_ref] = binding
        for item in self.contract["task"]["inputs"]:
            binding = binding_by_input.get(item["id"])
            if binding is None:
                raise ContractError(f"task input has no runtime binding: {item['id']}")
            try:
                value = self._resolve(binding["from_ref"], context)
            except KeyError:
                value = MISSING
            if item["required"] is True and (value is MISSING or value is None or value == ""):
                raise RuntimeFailure(
                    "input",
                    "INPUT_REQUIRED",
                    "validation",
                    False,
                    binding["from_ref"],
                    item["type"],
                    None,
                    "Forneça o campo obrigatório no objeto de entrada.",
                )
            if value is not MISSING:
                expected = item["type"]
                observed = value
                if "[*]" in binding["from_ref"] and expected != "list":
                    observed_values = value if isinstance(value, list) else [value]
                else:
                    observed_values = [value]
                valid = {
                    "string": lambda candidate: isinstance(candidate, str),
                    "integer": lambda candidate: isinstance(candidate, int) and not isinstance(candidate, bool),
                    "decimal": lambda candidate: isinstance(candidate, (int, float, Decimal)) and not isinstance(candidate, bool),
                    "boolean": lambda candidate: isinstance(candidate, bool),
                    "object": lambda candidate: isinstance(candidate, dict),
                    "list": lambda candidate: isinstance(candidate, list),
                }[expected]
                valid = all(valid(candidate) for candidate in observed_values)
                if not valid:
                    raise RuntimeFailure(
                        "input",
                        "INPUT_TYPE",
                        "validation",
                        False,
                        binding["from_ref"],
                        expected,
                        type(observed).__name__,
                        "Corrija o tipo do campo de entrada.",
                    )
        for constraint in self.contract["api_model"]["constraints"]:
            predicate = self.predicates[constraint["predicate_ref"]]
            if not self._evaluate_predicate(predicate, context):
                raise RuntimeFailure(
                    "input",
                    "INPUT_CONSTRAINT",
                    "validation",
                    False,
                    predicate["left_ref"],
                    predicate["right_literal"],
                    self._resolve(predicate["left_ref"], context, None),
                    "Ajuste o campo para atender à constraint documentada pela API.",
                )

    def _materialize_payload(self, context: dict[str, Any]) -> None:
        pivot_step_ref = self.contract["workflow"]["pivot"]["step_ref"]
        pivot_step = next(step for step in self.contract["workflow"]["steps"] if step["id"] == pivot_step_ref)
        serialization_binding = next(
            self.bindings[binding_id]
            for binding_id in pivot_step["input_binding_refs"]
            if self.bindings[binding_id]["transform"]["kind"] == "serialize_json"
        )
        source_ref = serialization_binding["from_ref"]
        if not isinstance(source_ref, str) or not source_ref.startswith("state."):
            raise ContractError("pivot serialization binding must read a state path")
        payload_path = source_ref.split(".", 1)[1]
        for binding in self.bindings.values():
            if binding["destination"]["location"] != "state":
                continue
            destination_path = binding["destination"]["path"]
            if destination_path != payload_path and not destination_path.startswith(payload_path + "."):
                continue
            self._apply_binding(binding["id"], context)

    def _operation_form(self, operation: dict[str, Any], binding_ids: list[str], context: dict[str, Any]) -> dict[str, Any]:
        form: dict[str, Any] = {}
        for binding_id in binding_ids:
            binding = self.bindings[binding_id]
            if binding["destination"]["location"] != "request":
                continue
            path = binding["destination"]["path"]
            if not path.startswith("form."):
                raise ContractError(f"unsupported request destination: {path}")
            form[path.split(".", 1)[1]] = self._binding_value(binding_id, context)
        top_level_fields = [field for field in operation["request"]["fields"] if "." not in field["path"]]
        field_paths = {field["path"] for field in top_level_fields}
        if not set(form).issubset(field_paths):
            raise ContractError(f"binding generated undeclared request field for {operation['id']}")
        for field in top_level_fields:
            if field["required"] is True and field["path"] not in form:
                raise ContractError(f"required request field not bound for {operation['id']}: {field['path']}")
        return form

    @staticmethod
    def _signal_value(signal: dict[str, Any], response: TransportResponse) -> Any:
        if signal["channel"] == "http_status":
            return response.status
        if signal["channel"] == "response_body":
            try:
                return get_path(response.body, signal["path"])
            except KeyError:
                return MISSING
        return MISSING

    @staticmethod
    def _compare(operator: str, left: Any, right: Any) -> bool:
        if operator == "equals":
            return left == right
        if operator == "not_equals":
            return left != right
        if operator == "exists":
            return left is not MISSING
        if operator == "absent":
            return left is MISSING
        if operator == "in":
            return left in right
        if operator == "gt":
            return left > right
        if operator == "gte":
            return left >= right
        if operator == "lt":
            return left < right
        if operator == "lte":
            return left <= right
        if operator == "matches":
            return __import__("re").search(str(right), str(left)) is not None
        raise ContractError(f"unsupported operator: {operator}")

    def _signal_matches(self, signal_id: str, response: TransportResponse) -> bool:
        signal = self.signals[signal_id]
        return self._compare(signal["operator"], self._signal_value(signal, response), signal["expected"])

    def _api_failure(self, operation: dict[str, Any], response: TransportResponse) -> RuntimeFailure | None:
        for error in operation["response"]["error_contracts"]:
            if not self._signal_matches(error["signal_ref"], response):
                continue
            action = self.actions[error["action_ref"]]
            params = {row["name"]: row["value"] for row in action["parameters"]}
            code_signal = self.signals[action["target_ref"]]
            received = self._signal_value(code_signal, response)
            return RuntimeFailure(
                "api",
                params.get("code", "API_ERROR"),
                params.get("kind", "api_rejection"),
                received in params.get("retryable_codes", []),
                None,
                "successful API response",
                received,
                params.get("suggestion", "Inspect the API error."),
            )
        return None

    def _send(self, operation: dict[str, Any], binding_ids: list[str], context: dict[str, Any], base_url: str) -> TransportResponse:
        form = self._operation_form(operation, binding_ids, context)
        response = self.transport.send(base_url, operation["invocation"], form, self.timeout)
        failure = self._api_failure(operation, response)
        if failure:
            raise failure
        for signal_id in operation["response"]["success_signal_refs"]:
            if not self._signal_matches(signal_id, response):
                raise RuntimeFailure(
                    "api",
                    "API_SUCCESS_CONTRACT_VIOLATION",
                    "unexpected_response",
                    False,
                    self.signals[signal_id]["path"],
                    self.signals[signal_id]["expected"],
                    self._signal_value(self.signals[signal_id], response),
                    "Inspecione o retorno; ele não satisfaz os sinais de sucesso documentados.",
                )
        return response

    def _is_empty(self, operation: dict[str, Any], response: TransportResponse) -> bool:
        return any(self._signal_matches(signal_id, response) for signal_id in operation["response"]["empty_signal_refs"])

    def _send_allow_empty(
        self, operation: dict[str, Any], binding_ids: list[str], context: dict[str, Any], base_url: str
    ) -> TransportResponse:
        form = self._operation_form(operation, binding_ids, context)
        response = self.transport.send(base_url, operation["invocation"], form, self.timeout)
        if self._is_empty(operation, response):
            return response
        failure = self._api_failure(operation, response)
        if failure:
            raise failure
        for signal_id in operation["response"]["success_signal_refs"]:
            if not self._signal_matches(signal_id, response):
                raise RuntimeFailure(
                    "api",
                    "API_SUCCESS_CONTRACT_VIOLATION",
                    "unexpected_response",
                    False,
                    self.signals[signal_id]["path"],
                    self.signals[signal_id]["expected"],
                    self._signal_value(self.signals[signal_id], response),
                    "Inspecione o retorno inesperado.",
                )
        return response

    @staticmethod
    def _collection_from_wildcard(response: dict[str, Any], wildcard_path: str) -> list[Any]:
        return get_path(response, wildcard_path, [])

    def _run_resolver(
        self, resolver: dict[str, Any], context: dict[str, Any], base_url: str
    ) -> tuple[int, dict[str, Any] | None]:
        operation = self.operations[resolver["operation_ref"]]
        pagination = operation["response"]["pagination"]
        page_binding = self.bindings[pagination["request_binding_refs"][0]] if pagination["mode"] != "none" else None
        response_fields = {row["id"]: row for row in operation["response"]["fields"]}
        result_paths = [response_fields[key["field_ref"]]["path"] for key in resolver["blocking_keys"]]
        container_path = result_paths[0].split("[*]", 1)[0]
        match_tail_paths = [path.split("[*].", 1)[1] for path in result_paths]
        exactness = [key["exactness"] for key in resolver["blocking_keys"]]
        if len(resolver["input_refs"]) != len(resolver["blocking_keys"]):
            raise ContractError("resolver input_refs must align positionally with blocking_keys")
        task_input_binding: dict[str, dict[str, Any]] = {}
        for binding in self.bindings.values():
            task_input_ref = self._args(binding).get("task_input_ref")
            if isinstance(task_input_ref, str):
                task_input_binding[task_input_ref] = binding
        expected_values: list[Any] = []
        for input_ref in resolver["input_refs"]:
            binding = task_input_binding.get(input_ref)
            if binding is None or binding["from_ref"] is None:
                raise ContractError(f"resolver input has no task binding: {input_ref}")
            expected_values.append(self._resolve(binding["from_ref"], context))
        matches: list[dict[str, Any]] = []
        page = 1
        while True:
            if page_binding is not None:
                set_path(context["state"], page_binding["from_ref"].split(".", 1)[1], page)
            response = self._send_allow_empty(operation, resolver["query_binding_refs"], context, base_url)
            if self._is_empty(operation, response):
                break
            rows = self._collection_from_wildcard(response.body, container_path)
            for wrapped in rows:
                candidate = wrapped
                candidate_paths = match_tail_paths
                values = [get_path(candidate, path, MISSING) for path in candidate_paths]
                checks: list[bool] = []
                for actual, expected, mode in zip(values, expected_values, exactness):
                    if mode == "normalized":
                        checks.append(_digits(actual) == _digits(expected))
                    else:
                        checks.append(str(actual) == str(expected))
                if checks and all(checks):
                    matches.append(candidate)
            if pagination["mode"] == "none":
                break
            page_field, pages_field = [response_fields[ref]["path"] for ref in pagination["response_field_refs"][:2]]
            current_page = int(get_path(response.body, page_field))
            total_pages = int(get_path(response.body, pages_field))
            if current_page >= total_pages:
                break
            page += 1
        unique: dict[str, dict[str, Any]] = {}
        id_path = next(
            field["path"].split("[*].", 1)[1]
            for field in operation["response"]["fields"]
            if field["path"].endswith(".id") and "[*]" in field["path"]
        )
        for match in matches:
            unique[str(get_path(match, id_path))] = match
        matches = list(unique.values())
        success_predicate = self.predicates[resolver["outcomes"]["success_predicate_ref"]]
        count_ref = success_predicate["left_ref"]
        if not isinstance(count_ref, str) or not count_ref.startswith("state."):
            raise ContractError("resolver success predicate must compare a state count")
        set_path(context["state"], count_ref.split(".", 1)[1], len(matches))
        if len(matches) == 1:
            context["resolver"] = {"match": matches[0]}
            for binding_id in resolver["produced_binding_refs"]:
                self._apply_binding(binding_id, context)
        return len(matches), matches[0] if len(matches) == 1 else None

    def _evaluate_predicate(self, predicate: dict[str, Any], context: dict[str, Any]) -> bool:
        if predicate["operator"] == "always":
            return True
        left = self._resolve(predicate["left_ref"], context, MISSING)
        right = (
            self._resolve(predicate["right_ref"], context, MISSING)
            if predicate["right_ref"] is not None
            else predicate["right_literal"]
        )
        return self._compare(predicate["operator"], left, right)

    def _plan(self, context: dict[str, Any]) -> tuple[dict[str, Any], str]:
        pivot = self.contract["workflow"]["pivot"]
        pivot_operation = self.operations[self.contract["task"]["pivot_ref"]]
        field_map = {
            field["id"]: field["path"]
            for field in pivot_operation["request"]["fields"]
        }
        write_step = next(step for step in self.contract["workflow"]["steps"] if step["id"] == pivot["step_ref"])
        serialization_binding = next(
            self.bindings[binding_id]
            for binding_id in write_step["input_binding_refs"]
            if self.bindings[binding_id]["transform"]["kind"] == "serialize_json"
        )
        payload_ref = serialization_binding["from_ref"]
        if not isinstance(payload_ref, str):
            raise ContractError("pivot payload binding needs a source ref")
        payload = self._resolve(payload_ref, context)
        body_field = next(
            field
            for field in pivot_operation["request"]["fields"]
            if "." not in field["path"] and field["type"] == "object"
        )
        prefix = body_field["path"] + "."
        preview: dict[str, Any] = {}
        for field_ref in pivot["preview_field_refs"]:
            path = field_map[field_ref]
            if path.startswith(prefix):
                preview[path] = get_path(payload, path[len(prefix) :], None)
        resolved_resources = {
            self.bindings[binding_id]["destination"]["path"]: self._resolve(
                "state." + self.bindings[binding_id]["destination"]["path"], context, None
            )
            for resolver in self.resolvers.values()
            for binding_id in resolver["produced_binding_refs"]
            if self.bindings[binding_id]["destination"]["location"] == "state"
        }
        plan = {
            "command": self.contract["task"]["command"],
            "resolved_resources": resolved_resources,
            "values": preview,
            "intended_effects": pivot["intended_effect_refs"],
            "neutralized_effects": pivot["neutralized_effect_refs"],
            "nonblocking_gaps": [gap["id"] for gap in self.contract["gaps"] if not gap["blocking"]],
        }
        return plan, hashlib.sha256(canonical_json(plan).encode("utf-8")).hexdigest()

    def _verify_invariants(self, context: dict[str, Any]) -> None:
        for invariant in self.contract["workflow"]["safety"]["invariants"]:
            predicate = self.predicates[invariant["predicate_ref"]]
            if not self._evaluate_predicate(predicate, context):
                raise RuntimeFailure(
                    "verification",
                    "FORBIDDEN_EFFECT_DETECTED",
                    "invariant_violation",
                    False,
                    predicate["left_ref"],
                    self._resolve(predicate["right_ref"], context, None),
                    self._resolve(predicate["left_ref"], context, None),
                    "O recurso relacionado mudou; interrompa e investigue antes de nova escrita.",
                )

    def _verify_order(self, context: dict[str, Any], base_url: str) -> dict[str, Any]:
        read_back_ref = self.operations[self.contract["task"]["pivot_ref"]]["reliability"]["read_back_operation_ref"]
        verify_step = next(
            step
            for step in self.contract["workflow"]["steps"]
            if step["kind"] == "verify" and step["uses_ref"] == read_back_ref
        )
        response = self._send(self.operations[verify_step["uses_ref"]], verify_step["input_binding_refs"], context, base_url)
        for binding_id in verify_step["output_binding_refs"]:
            self._apply_binding(binding_id, context, source=response.body)
        post_resolve_step = next(
            step
            for step in self.contract["workflow"]["steps"]
            if step["kind"] == "verify" and step["uses_ref"] in self.resolvers
        )
        post_resolver = self.resolvers[post_resolve_step["uses_ref"]]
        count, _ = self._run_resolver(post_resolver, context, base_url)
        if count != 1:
            raise RuntimeFailure(
                "verification",
                "FORBIDDEN_EFFECT_DETECTED",
                "related_resource_identity_changed",
                False,
                None,
                1,
                count,
                "A identidade do recurso relacionado não permaneceu única; não repita a escrita.",
            )
        for binding_id in post_resolve_step["output_binding_refs"]:
            self._apply_binding(binding_id, context)
        contact_step = next(
            step
            for step in self.contract["workflow"]["steps"]
            if step["kind"] == "verify" and step["uses_ref"] in self.operations and step["id"] != verify_step["id"]
        )
        contact_response = self._send(
            self.operations[contact_step["uses_ref"]], contact_step["input_binding_refs"], context, base_url
        )
        for binding_id in contact_step["output_binding_refs"]:
            self._apply_binding(binding_id, context, source=contact_response.body)
        self._verify_invariants(context)
        return context["output"]["data"]

    def _reconcile(self, context: dict[str, Any], base_url: str) -> bool:
        resolver_ref = self.operations[self.contract["task"]["pivot_ref"]]["reliability"]["unknown_commit_action_ref"]
        action = self.actions[resolver_ref]
        resolver = self.resolvers[action["target_ref"]]
        count, _ = self._run_resolver(resolver, context, base_url)
        if count == 1:
            return True
        if count > 1:
            params = self._action_parameters(resolver["ambiguity_action_ref"])
            raise RuntimeFailure(
                "resolution",
                params["code"],
                "ambiguous",
                False,
                None,
                1,
                count,
                params["suggestion"],
                state="incerto",
            )
        return False

    def run(
        self,
        *,
        input_data: dict[str, Any] | None,
        base_url: str,
        state_dir: Any,
        yes: bool,
        dry_run: bool = False,
        resume: str | None = None,
        hooks: dict[str, Callable[[dict[str, Any]], None]] | None = None,
    ) -> dict[str, Any]:
        hooks = hooks or {}
        writes = 0
        try:
            journal = Journal(state_dir, resume, create=resume is None)
            records = journal.read() if resume is not None else []
            if resume is not None:
                started = next((row["data"] for row in records if row["event"] == "started"), None)
                if started is None:
                    raise JournalError("journal has no started event")
                input_data = started["input"]
                saved_base = started["base_url"]
                if base_url.rstrip("/") != saved_base.rstrip("/"):
                    raise JournalError("resume base URL does not match original run")
            elif input_data is None:
                raise RuntimeFailure("input", "INPUT_REQUIRED", "validation", False, None, "object", None, "Forneça --input.")
            assert input_data is not None
            context: dict[str, Any] = {
                "input": copy.deepcopy(input_data),
                "env": self.environment,
                "state": {},
                "output": {},
                "response": {},
                "resolver": {},
            }
            if resume is None:
                journal.append("started", {"input": input_data, "base_url": base_url})
            official_base = self.contract["api_model"]["base_url"].rstrip("/")
            if self.contract["task"]["status"] == "BLOCKED_LIVE" and base_url.rstrip("/") == official_base:
                blocking = self.contract["task"]["blocking_gap_refs"]
                envelope = self._common(journal.run_id, "blocked", "blocked")
                envelope.update({"gaps": blocking, "required_action": "Resolva os gaps bloqueantes do contrato.", "writes": 0})
                return self._emit(envelope)
            try:
                token_binding = next(
                    binding
                    for binding in self.bindings.values()
                    if binding["destination"]["location"] == "request"
                    and binding["destination"]["path"].split(".")[-1] == self.contract["api_model"]["auth"]["name"]
                )
                try:
                    token = self._resolve(token_binding["from_ref"], context)
                except KeyError:
                    token = MISSING
            except StopIteration as exc:
                raise ContractError("auth has no runtime binding") from exc
            if token is MISSING or not str(token).strip():
                envelope = self._common(journal.run_id, "blocked", "blocked")
                envelope.update(
                    {
                        "gaps": ["missing-live-credential"],
                        "required_action": f"Defina {token_binding['from_ref'].split('.', 1)[-1]} com uma credencial autorizada.",
                        "writes": 0,
                    }
                )
                journal.append("blocked", {"reason": "missing_credential"})
                return self._emit(envelope)
            self._validate_input(context)
            self._materialize_payload(context)

            pivot = self.contract["workflow"]["pivot"]
            neutralization_ok = all(
                self._evaluate_predicate(
                    self.predicates[
                        next(
                            effect["trigger_predicate_ref"]
                            for operation in self.operations.values()
                            for effect in operation["effects"]
                            if effect["id"] == effect_ref
                        )
                    ],
                    context,
                )
                is False
                for effect_ref in pivot["neutralized_effect_refs"]
                if next(
                    effect
                    for operation in self.operations.values()
                    for effect in operation["effects"]
                    if effect["id"] == effect_ref
                )["neutralization_binding_ref"] is not None
            )
            if not neutralization_ok:
                raise RuntimeFailure(
                    "contract",
                    "SAFETY_PRECONDITION_FAILED",
                    "unsafe_default",
                    False,
                    None,
                    "all dangerous defaults neutralized",
                    "neutralization predicate failed",
                    "Corrija o binding de neutralização no contrato antes da escrita.",
                )

            existing_resolver = self.resolvers[self.contract["task"]["resolver_refs"][0]]
            count, _ = self._run_resolver(existing_resolver, context, base_url)
            if count == 0:
                resolve_step = next(
                    step
                    for step in self.contract["workflow"]["steps"]
                    if step["uses_ref"] == existing_resolver["id"]
                )
                params = self._action_parameters(resolve_step["on_error_action_ref"])
                journal.append("blocked", {"reason": "resolver_empty"})
                envelope = self._common(journal.run_id, "blocked", "blocked")
                envelope.update(
                    {
                        "gaps": existing_resolver["gap_refs"],
                        "required_action": params["suggestion"],
                        "writes": 0,
                    }
                )
                return self._emit(envelope)
            if count > 1:
                params = self._action_parameters(existing_resolver["ambiguity_action_ref"])
                raise RuntimeFailure(
                    "resolution",
                    params["code"],
                    "ambiguous",
                    False,
                    None,
                    1,
                    count,
                    params["suggestion"],
                )

            before_step = next(step for step in self.contract["workflow"]["steps"] if step["kind"] == "read")
            before = self._send(self.operations[before_step["uses_ref"]], before_step["input_binding_refs"], context, base_url)
            for binding_id in before_step["output_binding_refs"]:
                self._apply_binding(binding_id, context, source=before.body)
            pivot_was_attempted = any(row["event"] == "pivot_attempt" for row in records)
            if not pivot_was_attempted:
                preflight_resolver = self.resolvers[self.contract["task"]["resolver_refs"][1]]
                duplicate_count, _ = self._run_resolver(preflight_resolver, context, base_url)
                if duplicate_count:
                    preflight_step = next(
                        step
                        for step in self.contract["workflow"]["steps"]
                        if step["uses_ref"] == preflight_resolver["id"]
                    )
                    params = self._action_parameters(preflight_step["on_error_action_ref"])
                    journal.append("blocked", {"reason": params["code"]})
                    envelope = self._common(journal.run_id, "blocked", "blocked")
                    envelope.update(
                        {
                            "gaps": [params["code"]],
                            "required_action": params["suggestion"],
                            "writes": 0,
                        }
                    )
                    return self._emit(envelope)
            plan, plan_hash = self._plan(context)
            journal.append("preview", {"plan": plan, "plan_hash": plan_hash})
            if dry_run or not yes:
                outcome = "dry_run" if dry_run else "preview"
                state = "dry_run" if dry_run else "preview"
                envelope = self._common(journal.run_id, outcome, state)
                envelope.update(
                    {
                        "plan": plan,
                        "plan_hash": plan_hash,
                        "intended_effects": pivot["intended_effect_refs"],
                        "neutralized_effects": pivot["neutralized_effect_refs"],
                        "writes": 0,
                    }
                )
                journal.append(outcome, {"writes": 0})
                return self._emit(envelope)

            if resume is not None and any(row["event"] == "succeeded" for row in records):
                previous = next(row["data"]["envelope"] for row in reversed(records) if row["event"] == "succeeded")
                return self._emit(previous)
            if resume is not None and any(row["event"] == "uncertain" for row in records):
                if not self._reconcile(context, base_url):
                    pivot_operation = self.operations[self.contract["task"]["pivot_ref"]]
                    reconcile_action = self.actions[pivot_operation["reliability"]["unknown_commit_action_ref"]]
                    params = self._action_parameters(reconcile_action["id"])
                    raise RuntimeFailure(
                        "transport",
                        params["on_empty"],
                        "unknown_commit",
                        False,
                        None,
                        "one exact read-back result",
                        0,
                        params["suggestion"],
                        state="incerto",
                    )
                data = self._verify_order(context, base_url)
                envelope = self._common(journal.run_id, "ok", "succeeded")
                envelope.update({"data": data, "warnings": ["Resultado reconciliado após timeout."], "next_steps": [], "writes": 1})
                journal.append("succeeded", {"envelope": envelope})
                return self._emit(envelope)

            already_attempted = resume is not None and pivot_was_attempted
            if already_attempted:
                if not self._reconcile(context, base_url):
                    raise RuntimeFailure(
                        "journal",
                        "PIVOT_ALREADY_ATTEMPTED",
                        "resume_safety",
                        False,
                        None,
                        "reconciled result",
                        "no exact result",
                        "Não repita a escrita; inspecione o estado externo.",
                        state="incerto",
                    )
                data = self._verify_order(context, base_url)
                envelope = self._common(journal.run_id, "ok", "succeeded")
                envelope.update({"data": data, "warnings": ["Resultado recuperado pelo journal."], "next_steps": [], "writes": 1})
                journal.append("succeeded", {"envelope": envelope})
                return self._emit(envelope)

            journal.append("write_ahead", {"plan_hash": plan_hash, "idempotency_key": plan_hash})
            if "after_write_ahead" in hooks:
                hooks["after_write_ahead"]({"run_id": journal.run_id, "plan_hash": plan_hash})
            write_step = next(step for step in self.contract["workflow"]["steps"] if step["kind"] == "write")
            journal.append("pivot_attempt", {"operation_ref": write_step["uses_ref"]})
            try:
                response = self._send(
                    self.operations[write_step["uses_ref"]], write_step["input_binding_refs"], context, base_url
                )
                writes = 1
            except TransportFailure as exc:
                if exc.kind == "timeout_after_send":
                    journal.append("uncertain", {"kind": exc.kind})
                    timeout_action = self._transport_action(exc.kind)
                    if timeout_action is None:
                        raise ContractError(f"transport failure has no typed action: {exc.kind}")
                    params = self._action_parameters(timeout_action["id"])
                    failure = RuntimeFailure(
                        "transport",
                        params["code"],
                        params["kind"],
                        False,
                        None,
                        "read-back on resume",
                        exc.kind,
                        params["suggestion"],
                        state="incerto",
                    )
                    return self._error(journal.run_id, failure, 1)
                raise
            for binding_id in write_step["output_binding_refs"]:
                self._apply_binding(binding_id, context, source=response.body)
            journal.append("pivot_result", {"order_id": context["state"].get("order_id")})
            data = self._verify_order(context, base_url)
            envelope = self._common(journal.run_id, "ok", "succeeded")
            envelope.update({"data": data, "warnings": [], "next_steps": [], "writes": writes})
            journal.append("succeeded", {"envelope": envelope})
            return self._emit(envelope)
        except RuntimeFailure as failure:
            return self._error(journal.run_id if "journal" in locals() else "unstarted", failure, writes)
        except TransportFailure as failure:
            matching_action = self._transport_action(failure.kind)
            params = self._action_parameters(matching_action["id"]) if matching_action is not None else {}
            mapped = RuntimeFailure(
                "transport",
                params.get("code", "TRANSPORT_ERROR"),
                params.get("kind", failure.kind),
                bool(params.get("retryable", failure.kind == "connection")),
                None,
                "reachable API",
                failure.received or str(failure),
                params.get("suggestion", "Verifique a conectividade antes de decidir sobre nova tentativa."),
            )
            return self._error(journal.run_id if "journal" in locals() else "unstarted", mapped, writes)
        except (ContractError, JournalError, KeyError, ValueError, InvalidOperation) as failure:
            mapped = RuntimeFailure(
                "contract" if isinstance(failure, ContractError) else "journal",
                "CONTRACT_OR_JOURNAL_ERROR",
                type(failure).__name__,
                False,
                None,
                "valid contract and journal",
                str(failure),
                "Corrija o pacote ou journal antes de executar novamente.",
            )
            return self._error(journal.run_id if "journal" in locals() else "unstarted", mapped, writes)
