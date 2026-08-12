"""Gate de envelope (v0.3.3): valida cada envelope de exemplo do contrato
contra metodologia/nucleo-2/formato/envelope.schema.json (draft 2020-12).
Também computa o plano_hash real (SHA-256 do plano serializado canonicamente,
sem o campo plano_hash) para substituir o placeholder no contrato.
Uso (da raiz do projeto):
  .venv/Scripts/python.exe tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/validar_envelopes.py
"""
import hashlib
import json
import sys

import yaml
from jsonschema import Draft202012Validator

RAIZ = "C:/Users/gouve/Desktop/CLI AGENT-FIRST"
CONTRATO = RAIZ + "/tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml"
SCHEMA = RAIZ + "/metodologia/nucleo-2/formato/envelope.schema.json"

contrato = yaml.safe_load(open(CONTRATO, encoding="utf-8"))
schema = json.load(open(SCHEMA, encoding="utf-8"))

exemplos = contrato["saidas"]["exemplos"]

# plano_hash real: SHA-256 do plano canonico sem o campo plano_hash
plano = dict(exemplos["previa"]["plano"])
plano.pop("plano_hash", None)
canonico = json.dumps(plano, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
plano_hash = hashlib.sha256(canonico.encode("utf-8")).hexdigest()
print(f"PLANO_HASH_COMPUTADO={plano_hash}")

# injeta o hash computado nos exemplos que carregam plano (previa e dry_run
# compartilham o mesmo objeto via âncora YAML)
exemplos["previa"]["plano"]["plano_hash"] = plano_hash

v = Draft202012Validator(schema)
falhas = 0
for nome, envelope in exemplos.items():
    erros = sorted(v.iter_errors(envelope), key=lambda e: list(e.absolute_path))
    if not erros:
        print(f"[OK] {nome}: 0 violacoes")
    else:
        falhas += len(erros)
        print(f"[FALHA] {nome}: {len(erros)} violacao(oes)")
        for e in erros:
            caminho = "/".join(str(p) for p in e.absolute_path) or "(raiz)"
            print(f"  - {caminho}: {e.message}")

print(f"RESULTADO: {'PASS' if falhas == 0 else 'FAIL'} ({falhas} violacoes)")
sys.exit(0 if falhas == 0 else 1)
