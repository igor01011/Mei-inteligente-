#!/usr/bin/env python3
"""Diagnóstico rápido da skill: estado da memória e validade dos playbooks.

Cada arquivo em references/ começa com:
  revisado_em: AAAA-MM-DD
  validade_dias: N
Arquivos vencidos devem ser revisados via busca na web quando a tarefa depender deles.
"""
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from memoria import pasta_memoria, gravavel  # noqa: E402

SKILL = Path(__file__).resolve().parent.parent
hoje = dt.date.today()

mem = pasta_memoria()
perfil = (mem / "perfil-da-marca.md").read_text(encoding="utf-8")
aprend = (mem / "aprendizados.md").read_text(encoding="utf-8")
n_aprend = len(re.findall(r"^- \[", aprend, re.M))
vazio = "status: vazio" in perfil
suposicoes = len(re.findall(r"^- .*\[SUPOSIÇÃO\]", perfil, re.M))

print(f"MEMÓRIA: {mem} ({'gravável' if gravavel(mem) else 'somente leitura → salvar com empacotar.py'})")
print(f"  perfil: {'VAZIO → fazer onboarding curto' if vazio else 'preenchido'}"
      + (f" | {suposicoes} suposição(ões) a confirmar" if suposicoes else ""))
print(f"  aprendizados registrados: {n_aprend}")

print("PLAYBOOKS:")
vencidos = []
for f in sorted((SKILL / "references").glob("*.md")):
    cab = f.read_text(encoding="utf-8")[:400]
    r = re.search(r"revisado_em:\s*(\d{4}-\d{2}-\d{2})", cab)
    v = re.search(r"validade_dias:\s*(\d+)", cab)
    if not r:
        print(f"  ? {f.name}: sem data de revisão")
        continue
    idade = (hoje - dt.date.fromisoformat(r.group(1))).days
    lim = int(v.group(1)) if v else 180
    if idade > lim:
        vencidos.append(f.name)
        print(f"  ⚠ {f.name}: VENCIDO ({idade} dias; validade {lim}) → revisar via web se a tarefa usar")
    else:
        print(f"  ✓ {f.name}: ok ({idade}/{lim} dias)")
if not vencidos:
    print("  Todos os playbooks dentro da validade.")
