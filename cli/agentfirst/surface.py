"""Superfície do CLI (bloco 02 — N3-R-SUP-xx): gramática de comandos/flags,
slot→flag derivado do contrato, --help parsível, detecção de ambiente.

Nenhum identificador do caso é constante: as flags da folha derivam dos slots
do contrato (classes informable/requestable → flag direta; inferivel/derivavel
→ override, exceto gerado_por: cli, que NUNCA tem flag — N3-R-SUP-02).
"""
from __future__ import annotations

import os
import re
import sys
from typing import Dict, List, Optional, Tuple

from .artifacts import Contrato, comando_do_contrato


class ErroUso(Exception):
    """kind usage — a chamada não aconteceu (exit 2)."""


def kebab(nome: str) -> str:
    return nome.replace(".", "-").replace("[]", "").replace("_", "-")


def flags_do_contrato(c: Contrato) -> Dict[str, dict]:
    """slot→flag (N3-R-SUP-02). Convenções (L-N3-SUP-2): kebab-case; o slot
    `<prefixo>.nome` encurta para `--<prefixo>` (o slot raiz vira flag curta)."""
    out: Dict[str, dict] = {}
    for s in c.raw.get("slots") or []:
        nome = s.get("nome", "")
        classe = s.get("classe")
        if "[]" in nome:
            continue  # coleções via flag repetível de item (N3-R-SUP-03)
        if s.get("gerado_por") == "cli":
            continue  # humano nunca é fonte de chave técnica
        if classe in ("informable", "requestable", "inferivel", "derivavel"):
            if nome.endswith(".nome"):
                fl = "--" + kebab(nome[: -len(".nome")])
            else:
                fl = "--" + kebab(nome)
            out[fl] = {"slot": nome, "classe": classe,
                       "obrigatorio": bool(s.get("obrigatorio_no_pivot"))}
    return out


def subcampos_item(c: Contrato) -> Dict[str, bool]:
    """Subcampos do --item: obrigatórios conforme o contrato (N3-R-SUP-03)."""
    out = {}
    for s in c.raw.get("slots") or []:
        nome = s.get("nome", "")
        m = re.match(r"^\w+\[\]\.(\w+)$", nome)
        if m:
            out[m.group(1)] = bool(s.get("obrigatorio_no_pivot"))
    return out


def _singular(prefixo: str) -> str:
    if prefixo.endswith("ns"):
        return prefixo[:-2] + "m"   # itens → item
    if prefixo.endswith("s"):
        return prefixo[:-1]
    return prefixo


def flag_colecao(c: Contrato) -> str:
    """Flag da coleção: '--' + prefixo singularizado (decisão de design — L-N3-SUP-1/2)."""
    for s in c.raw.get("slots") or []:
        nome = s.get("nome", "")
        if "[]" in nome:
            return "--" + _singular(nome.split("[]")[0])
    return "--item"


def subcampos_item_classe(c: Contrato, subcampo: str) -> str:
    for s in c.raw.get("slots") or []:
        if re.match(rf"^\w+\[\]\.{re.escape(subcampo)}$", s.get("nome", "")):
            return s.get("classe", "data")
    return "data"


def parse_item(valor: str, c: Contrato) -> dict:
    sub = subcampos_item(c)
    item = {}
    for par in valor.split(","):
        if "=" not in par:
            raise ErroUso(f"--item mal formado: '{par}' (esperado chave=valor)")
        k, v = par.split("=", 1)
        k, v = k.strip(), v.strip()
        if k not in sub:
            raise ErroUso(f"--item com subcampo desconhecido: '{k}' "
                          f"(válidos: {', '.join(sorted(sub))})")
        if k in ("quantidade", "valor_unitario"):
            try:
                v = float(v)
            except ValueError:
                raise ErroUso(f"--item: {k} não numérica: '{v}'")
        item[k] = v
    for k, obr in sub.items():
        # obrigatórios no parse: só informable; requestable ausente vira
        # confirmation_required na engine (N3-R-SUP-06), não erro de parse
        espec = next(s for s in c.raw["slots"] if re.match(rf"^\w+\[\]\.{k}$", s["nome"]))
        if obr and espec.get("classe") == "informable" and k not in item:
            raise ErroUso(f"--item sem subcampo obrigatório: '{k}'")
    return item


GLOBAL_FLAGS = {"--json", "--agent", "--non-interactive", "--yes", "--dry-run", "--help"}


def detectar_nao_interativo() -> bool:
    """(N3-R-SUP-05) stdout/stdin sem TTY ou CI ⇒ não-interativo."""
    if os.environ.get("CI"):
        return True
    try:
        return not (sys.stdin.isatty() and sys.stdout.isatty())
    except Exception:
        return True


def parse_argv(argv: List[str], c: Contrato) -> dict:
    comando = comando_do_contrato(c.id)
    flags = flags_do_contrato(c)
    out = {"comando": None, "global": set(), "slots": {}, "itens": [],
           "resume": None, "disposicao": None, "valores": {}}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in GLOBAL_FLAGS:
            out["global"].add(a)
            i += 1
            continue
        if a == "--resume":
            i += 1
            if i >= len(argv):
                raise ErroUso("--resume exige <run-id>")
            out["resume"] = argv[i]
            i += 1
            continue
        if a == "--disposicao":
            i += 1
            if i >= len(argv):
                raise ErroUso("--disposicao exige valor")
            out["disposicao"] = argv[i]
            i += 1
            continue
        if a == "--set":
            i += 1
            if i >= len(argv) or "=" not in argv[i]:
                raise ErroUso("--set exige campo=valor")
            k, v = argv[i].split("=", 1)
            out["valores"]["campo"], out["valores"]["valor"] = k, v
            i += 1
            continue
        if a == "--slot":
            i += 1
            out["valores"]["slot"] = argv[i]
            i += 1
            continue
        if a == "--candidato":
            i += 1
            out["valores"]["candidato"] = argv[i]
            i += 1
            continue
        if a == "--motivo":
            i += 1
            out["valores"]["motivo"] = argv[i]
            i += 1
            continue
        if a in ("--contrato", "--odg", "--catalogo", "--schema", "--state-dir",
                 "--base-url"):
            i += 1
            if i >= len(argv):
                raise ErroUso(f"{a} exige valor")
            out["valores"][a[2:].replace("-", "_")] = argv[i]
            i += 1
            continue
        if a == flag_colecao(c):
            i += 1
            if i >= len(argv):
                raise ErroUso(f"{flag_colecao(c)} exige valor")
            out["itens"].append(parse_item(argv[i], c))
            i += 1
            continue
        if a.startswith("--"):
            if a in flags:
                i += 1
                if i >= len(argv):
                    raise ErroUso(f"{a} exige valor")
                out["slots"][flags[a]["slot"]] = argv[i]
                i += 1
                continue
            raise ErroUso(f"flag desconhecida: {a}")
        if out["comando"] is None:
            if a != comando:
                raise ErroUso(f"comando desconhecido: {a} (disponível: {comando})")
            out["comando"] = a
            i += 1
            continue
        raise ErroUso(f"argumento inesperado: {a}")
    return out


def parse_disposicao(texto: Optional[str], valores: dict) -> Optional[dict]:
    """Disposição estruturada (N3-R-SES-05/12) — enum fechado, nunca texto livre."""
    if texto is None:
        return None
    if texto not in ("confirmar", "corrigir", "trocar-candidato", "cancelar"):
        raise ErroUso(f"disposição fora do enum: {texto}")
    d = {"tipo": texto}
    if texto == "corrigir":
        if "campo" not in valores:
            raise ErroUso("corrigir exige --set campo=valor")
        d.update(campo=valores["campo"], valor=valores["valor"])
    elif texto == "trocar-candidato":
        if "slot" not in valores or "candidato" not in valores:
            raise ErroUso("trocar-candidato exige --slot <slot> --candidato <id|codigo>")
        d.update(slot=valores["slot"], candidato=valores["candidato"])
    elif texto == "cancelar":
        d["motivo"] = valores.get("motivo")
    return d


def help_raiz(c: Contrato, kind_table: Dict[str, dict]) -> str:
    comando = comando_do_contrato(c.id)
    linhas = [
        f"USO: <cli> [--json] [--agent|--non-interactive] <comando> [flags]",
        "",
        "COMANDOS:",
        f"  {comando}  — {c.raw['meta'].get('titulo', '')}",
        "",
        "FLAGS GLOBAIS:",
        "  --json               saída máquina (envelope; única saída estruturada)",
        "  --agent, --non-interactive   proíbe prompt; input humano vira erro tipado",
        "  --resume <run-id>    retoma um run pendente",
        "  --disposicao <confirmar|corrigir|trocar-candidato|cancelar>",
        "  --yes                bypass do gate único (plano é hasheado e registrado)",
        "",
        "ON ERROR (kind → exit → causa → correção):",
    ]
    for kind, t in kind_table.items():
        linhas.append(f"  {kind:22s} exit {t['exit_code']:<3d}")
    return "\n".join(linhas) + "\n"


def help_folha(c: Contrato, kind_table: Dict[str, dict]) -> str:
    comando = comando_do_contrato(c.id)
    flags = flags_do_contrato(c)
    sub = subcampos_item(c)
    raiz_flag = next((fl for fl, sp in sorted(flags.items())
                      if sp["obrigatorio"] and sp["classe"] == "informable"), "--<slot>")
    fl_col = flag_colecao(c)
    sub_obr = next((k for k, v in sorted(sub.items()) if v), "campo")
    linhas = [
        f"USO: <cli> {comando} {raiz_flag} <valor> {fl_col} {sub_obr}=<v>,... [opções]",
        "",
        f"TAREFA: {c.raw['meta'].get('titulo', '')} (contrato {c.id})",
        "",
        "FLAGS (slot do contrato — tipo, obrigatoriedade):",
    ]
    for fl, spec in sorted(flags.items()):
        obr = "obrigatória" if spec["obrigatorio"] and spec["classe"] in ("informable", "requestable") else "opcional"
        papel = "preenche o slot" if spec["classe"] in ("informable", "requestable") else f"override de slot {spec['classe']}"
        linhas.append(f"  {fl:24s} string  {obr:12s} {papel}: {spec['slot']}")
    linhas += [
        f"  {fl_col:24s} repetível; subcampos chave=valor separados por vírgula:",
        f"                           {', '.join(k + ' (' + ('obrigatório' if v and subcampos_item_classe(c, k) == 'informable' else subcampos_item_classe(c, k)) + ')' for k, v in sorted(sub.items()))}",
        "  --dry-run                executa até a fronteira do pivot, zero escrita (outcome dry_run)",
        "  --yes                    aprova o plano sem disposição (gate único)",
        "",
        "EXEMPLOS EXECUTÁVEIS:",
        f"  <cli> --json {comando} {raiz_flag} \"Fulana\" {fl_col} {sub_obr}=X,quantidade=2",
        f"  <cli> --json {comando} {raiz_flag} \"Fulana\" {fl_col} {sub_obr}=X,quantidade=2 --dry-run",
        f"  <cli> --json --resume WF-0123456789abcdef --disposicao confirmar",
        f"  <cli> --json --resume WF-0123456789abcdef --disposicao corrigir --set <slot>=<valor>",
        "",
        "ON ERROR (kind → exit → correção):",
    ]
    hints = {
        "usage": "corrija flags/argumentos (ver FLAGS acima)",
        "auth": "defina a credencial via variável de ambiente (nunca flag)",
        "confirmation_required": "passe a flag nomeada no hint (ex.: --yes, --item ...)",
        "timeout": "retente; em escrita o run entra em incerto — use --resume",
        "unavailable": "retente com backoff; use --resume para runs pendentes",
        "validation": "erro de negócio: veja codigo/campo/retentar_com no envelope",
        "conflict": "recurso já existe/divergente; obtenha o existente",
        "not_found": "re-resolva a referência indicada em campo",
        "internal": "bug do CLI; reporte com o run-id",
        "rate_limit": "aguarde o Retry-After do servidor",
        "parse": "resposta da API fora do envelope; reporte",
    }
    for kind, t in kind_table.items():
        linhas.append(f"  {kind:22s} exit {t['exit_code']:<3d} {hints.get(kind, '')}")
    return "\n".join(linhas) + "\n"
