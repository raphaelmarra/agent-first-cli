from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from test_architecture import (
    entry_mentions_literal,
    n1_model_and_provenance_artifacts,
    runtime_structured_loaders,
    shared_core_violations,
    trace_entries,
    unresolved_n1_models,
    workflow_artifacts,
)


pytestmark = pytest.mark.calibration


def write_yaml(path: Path, document: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")


def test_split_n1_model_and_provenance_are_evidence_not_workflow(tmp_path: Path):
    model = tmp_path / "model.any-name.yaml"
    provenance = tmp_path / "evidence.any-name.yaml"
    write_yaml(
        model,
        {
            "operations": [
                {
                    "endpoint": "pedido.incluir.php",
                    "provenance_ref": "SRC-ORDER-INCLUDE",
                    "steps": ["request", "response"],
                }
            ]
        },
    )
    write_yaml(
        provenance,
        {
            "sources": [
                {
                    "id": "SRC-ORDER-INCLUDE",
                    "url": "https://tiny.com.br/api-docs/api2-pedidos-incluir",
                    "locator": "pedido.cliente.atualizar_cliente",
                }
            ]
        },
    )
    models, sources = n1_model_and_provenance_artifacts(tmp_path)
    assert model in models
    assert model in sources and provenance in sources
    assert unresolved_n1_models(models, sources, tmp_path) == []
    assert workflow_artifacts(tmp_path) == []


def test_autonomous_workflow_and_runtime_loader_are_detected_without_filename_contract(
    tmp_path: Path,
):
    workflow = tmp_path / "opaque-data.yaml"
    write_yaml(
        workflow,
        {
            "task": "cadastrar-pedido",
            "slots": {"cliente": {"required": True}},
            "steps": [{"call": "pedido.incluir.php"}],
            "guards": [{"when": "confirmed"}],
        },
    )
    runner = tmp_path / "runner.py"
    runner.write_text(
        "import json\nfrom pathlib import Path\n"
        "contract = json.loads(Path('opaque-data.json').read_text())\n",
        encoding="utf-8",
    )
    assert workflow_artifacts(tmp_path) == [workflow]
    assert runtime_structured_loaders(tmp_path) == [runner]


def test_trace_entry_requires_source_locator_and_test_in_one_record(tmp_path: Path):
    trace = tmp_path / "final-map.json"
    trace.write_text(
        json.dumps(
            {
                "mappings": [
                    {
                        "literal": "atualizar_cliente",
                        "source": "https://tiny.com.br/api-docs/api2-pedidos-incluir",
                        "locator": "pedido.cliente.atualizar_cliente",
                        "test_id": "test_include_payload_explicitly_neutralizes_documented_default",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    entries = trace_entries(tmp_path)
    assert len(entries) == 1
    assert entry_mentions_literal(entries[0], "atualizar_cliente")


def test_shared_module_is_recognized_by_stem_as_well_as_directory(tmp_path: Path):
    transport = tmp_path / "transport.py"
    transport.write_text('ENDPOINT = "pedido.incluir.php"\n', encoding="utf-8")
    violations = shared_core_violations(tmp_path, {"pedido.incluir.php"})
    assert violations and violations[0].startswith("transport.py:")
