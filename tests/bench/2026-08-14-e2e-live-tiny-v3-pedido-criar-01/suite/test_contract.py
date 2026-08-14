from __future__ import annotations

from pathlib import Path

from tiny_v3_mock import CONTACT, PRODUCT


def test_dry_run_resolves_dependencies_and_writes_nothing(invoke, tiny_mock, fresh_input) -> None:
    completed, envelope = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        dry_run=True,
    )
    assert completed.returncode == 0
    assert envelope["outcome"] == "dry_run"
    assert tiny_mock.state.post_attempts == 0
    paths = [item["path"] for item in tiny_mock.state.requests]
    assert "/contatos" in paths
    assert f"/contatos/{CONTACT['id']}" in paths
    assert "/produtos" in paths
    assert f"/produtos/{PRODUCT['id']}" in paths
    assert "/pedidos" in paths


def test_happy_path_creates_exactly_one_order(invoke, tiny_mock, fresh_input) -> None:
    completed, envelope = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        yes=True,
    )
    assert completed.returncode == 0
    assert envelope["outcome"] == "ok"
    assert tiny_mock.state.post_attempts == 1
    assert tiny_mock.state.forbidden_writes == 0
    assert len(tiny_mock.state.orders) == 1
    order = next(iter(tiny_mock.state.orders.values()))
    assert order["ecommerce"]["numeroPedidoEcommerce"] == fresh_input["chaveExterna"]
    assert order["cliente"]["id"] == CONTACT["id"]
    assert order["itens"][0]["produto"]["id"] == PRODUCT["id"]


def test_missing_token_fails_before_io(invoke, tiny_mock, fresh_input) -> None:
    completed, envelope = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        yes=True,
        token=None,
    )
    assert completed.returncode != 0
    assert envelope["outcome"] in {"blocked", "error"}
    assert tiny_mock.state.requests == []


def test_ambiguous_customer_blocks_before_write(invoke, tiny_mock, fresh_input) -> None:
    fresh_input["cliente"]["codigo"] = "CLIENTE-AMBIGUO"
    completed, envelope = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        yes=True,
    )
    assert completed.returncode != 0
    assert envelope["outcome"] in {"blocked", "error"}
    assert tiny_mock.state.post_attempts == 0


def test_missing_product_blocks_before_write(invoke, tiny_mock, fresh_input) -> None:
    fresh_input["itens"][0]["codigoProduto"] = "PRODUTO-AUSENTE"
    completed, envelope = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        yes=True,
    )
    assert completed.returncode != 0
    assert envelope["outcome"] in {"blocked", "error"}
    assert tiny_mock.state.post_attempts == 0


def test_existing_external_key_prevents_duplicate(invoke, tiny_mock, fresh_input) -> None:
    tiny_mock.state.orders[7000] = {
        "id": 7000,
        "numeroPedido": "7000",
        "ecommerce": {"numeroPedidoEcommerce": fresh_input["chaveExterna"]},
        "cliente": CONTACT,
        "itens": [],
    }
    completed, envelope = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        yes=True,
    )
    assert completed.returncode != 0
    assert envelope["outcome"] == "blocked"
    assert tiny_mock.state.post_attempts == 0
    assert len(tiny_mock.state.orders) == 1


def test_post_commit_disconnect_resumes_without_second_post(
    invoke, tiny_mock, fresh_input, tmp_path: Path
) -> None:
    state_dir = tmp_path / "resume-state"
    tiny_mock.state.drop_after_commit = True
    first, uncertain = invoke(
        base_url=tiny_mock.base_url,
        input_data=fresh_input,
        state_dir=state_dir,
        yes=True,
    )
    assert first.returncode != 0
    assert uncertain["outcome"] == "uncertain"
    assert uncertain["run_id"]
    assert tiny_mock.state.post_attempts == 1
    assert len(tiny_mock.state.orders) == 1

    tiny_mock.state.drop_after_commit = False
    second, reconciled = invoke(
        base_url=tiny_mock.base_url,
        state_dir=state_dir,
        resume=uncertain["run_id"],
        yes=True,
    )
    assert second.returncode == 0
    assert reconciled["outcome"] == "ok"
    assert reconciled["run_id"] == uncertain["run_id"]
    assert tiny_mock.state.post_attempts == 1
    assert len(tiny_mock.state.orders) == 1
