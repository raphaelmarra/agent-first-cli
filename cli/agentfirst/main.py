"""Entry point do CLI agent-first. Orquestra: config → artefatos → superfície →
engine, com o emissor como único ponto de escrita (N3-R-ARQ-04).

Uso: python -m agentfirst [flags] <comando> [slots]
"""
from __future__ import annotations

import os
import re
import sys
from typing import List, Optional

from .artifacts import (ArtefatoInvalido, load_catalogo, load_contrato,
                        load_envelope_schema, load_odg, validar_referencias)
from .config import load_config, read_stdin_token
from .emitter import Emissor
from .engine import AbortarRun, Engine
from .journal import Journal, JournalError, LockError, RUN_ID_RE, abrir_run
from .ports import default_ports
from .surface import (ErroUso, comando_do_contrato, detectar_nao_interativo,
                      help_folha, help_raiz, parse_argv, parse_disposicao)
from .transport import Transporte

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_CONTRATO = os.path.join(
    REPO, "tests", "bench", "2026-08-12-n2-v033-envelope-er", "candidato-v033",
    "contrato-criar-pedido.v033.yaml")
DEFAULT_ODG = os.path.join(REPO, "casos", "tiny", "odg", "odg.yaml")
DEFAULT_CATALOGO = os.path.join(os.path.dirname(__file__), "catalog", "tiny-v2.catalog.yaml")
DEFAULT_SCHEMA = os.path.join(REPO, "metodologia", "nucleo-2", "formato", "envelope.schema.json")


def main(argv: Optional[List[str]] = None, *, emissor: Optional[Emissor] = None,
         ports=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    argv = list(sys.argv[1:] if argv is None else argv)
    # schema primeiro: a x-kind-table é a tabela de exit codes do CLI (dado)
    try:
        schema = load_envelope_schema(DEFAULT_SCHEMA)
    except ArtefatoInvalido as e:
        sys.stderr.write(f'{{"error": {{"kind": "internal", "message": "{e}"}}}}\n')
        return 1
    em = emissor or Emissor(schema)
    try:
        contrato_path = DEFAULT_CONTRATO
        odg_path = DEFAULT_ODG
        catalogo_path = DEFAULT_CATALOGO
        # pré-scan de caminhos (não-sensíveis)
        for i, a in enumerate(argv):
            if a == "--contrato" and i + 1 < len(argv):
                contrato_path = argv[i + 1]
            if a == "--odg" and i + 1 < len(argv):
                odg_path = argv[i + 1]
            if a == "--catalogo" and i + 1 < len(argv):
                catalogo_path = argv[i + 1]
        contrato = load_contrato(contrato_path)
        load_odg(odg_path)  # estrutural — validação de load (N3-R-ARQ-10)
        catalogo = load_catalogo(catalogo_path)
        validar_referencias(contrato, catalogo)
    except ArtefatoInvalido as e:
        return em.erro_protocolo("usage", f"artefato inválido no load: {e}")

    try:
        args = parse_argv(argv, contrato)
        disposicao = parse_disposicao(args["disposicao"], args["valores"])
    except ErroUso as e:
        return em.erro_protocolo("usage", str(e), hint="ver --help")

    comando = comando_do_contrato(contrato.id)
    if "--help" in args["global"] or (args["comando"] is None and not args["resume"]):
        if args["comando"] == comando:
            sys.stdout.write(help_folha(contrato, schema.kind_table))
        else:
            sys.stdout.write(help_raiz(contrato, schema.kind_table))
        return 0

    nao_interativo = detectar_nao_interativo() or \
        bool({"--agent", "--non-interactive", "--json"} & args["global"])

    cfg = load_config(flags={"base_url": args["valores"].get("base_url"),
                             "state_dir": args["valores"].get("state_dir")})
    base_url = cfg.base_url or catalogo.base_url
    ports = ports or default_ports()
    transporte = Transporte(ports, base_url, cfg.timeouts, cfg.retry)
    engine = Engine(contrato, catalogo, schema, transporte, em, token="")

    # credencial: env/arquivo/stdin, nunca flag (N3-R-CFG-01/02)
    token = cfg.token or read_stdin_token()
    if not token:
        return em.erro_protocolo(
            "auth", "credencial ausente em todas as fontes",
            hint="defina a variável de ambiente canônica AF_TOKEN, arquivo de config ou stdin em pipe")
    engine.token = token

    try:
        if args["resume"]:
            run_id = args["resume"]
            if not RUN_ID_RE.match(run_id):
                return em.erro_protocolo("usage", f"run-id inválido: {run_id}")
            try:
                j = abrir_run(cfg.state_dir, run_id)
            except JournalError as e:
                return em.erro_protocolo("usage", str(e))
            except LockError as e:
                return em.erro_protocolo("usage", str(e))
            try:
                try:
                    return engine.retomar(j, disposicao,
                                          yes="--yes" in args["global"],
                                          dry_run="--dry-run" in args["global"])
                except AbortarRun as e:
                    return e.exit_code
            finally:
                j.liberar_lock()
        if args["comando"] != comando:
            return em.erro_protocolo("usage", "nenhum comando informado",
                                     hint=f"comando disponível: {comando}")
        slots = dict(args["slots"])
        if args["itens"]:
            prefixo = next((s["nome"].split("[]")[0] for s in contrato.raw.get("slots", [])
                            if "[]" in s.get("nome", "")), "itens")
            slots[prefixo] = args["itens"]
        run_id = ports.idgen.new_key()
        j = Journal(cfg.state_dir, run_id)
        j.adquirir_lock()
        try:
            try:
                return engine.iniciar(j, slots,
                                      yes="--yes" in args["global"],
                                      dry_run="--dry-run" in args["global"])
            except AbortarRun as e:
                return e.exit_code
        finally:
            j.liberar_lock()
    except LockError as e:
        return em.erro_protocolo("usage", str(e))


if __name__ == "__main__":
    raise SystemExit(main())
