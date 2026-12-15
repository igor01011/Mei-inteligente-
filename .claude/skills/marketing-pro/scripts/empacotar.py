#!/usr/bin/env python3
"""Gera um novo .zip da skill com a memória atual embutida (para ambientes onde a skill é somente leitura).

Uso: empacotar.py [--saida caminho.zip] [--versao 1.2.0]
- Copia a memória em uso (pasta do projeto ou da skill) para dentro do pacote.
- Incrementa a versão (patch) no changelog se --versao não for informado.
O usuário reenvia o .zip em Configurações → Skills para "salvar" a evolução.
"""
import argparse
import datetime as dt
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from memoria import pasta_memoria  # noqa: E402

SKILL = Path(__file__).resolve().parent.parent
IGNORAR = {"__pycache__", ".DS_Store", ".teste_escrita"}

ap = argparse.ArgumentParser()
ap.add_argument("--saida")
ap.add_argument("--versao")
a = ap.parse_args()

with tempfile.TemporaryDirectory() as tmp:
    dst = Path(tmp) / "marketing-pro"
    shutil.copytree(SKILL, dst, ignore=shutil.ignore_patterns(*IGNORAR, "*.zip", "evals"))
    mem = pasta_memoria()
    for f in mem.glob("*.md"):
        shutil.copy(f, dst / "memoria" / f.name)

    ch = dst / "memoria" / "changelog.md"
    txt = ch.read_text(encoding="utf-8")
    vs = re.findall(r"v(\d+)\.(\d+)\.(\d+)", txt)
    if a.versao:
        nova = a.versao
    elif vs:
        M, m, p = map(int, vs[-1])
        nova = f"{M}.{m}.{p+1}"
    else:
        nova = "1.0.1"
    txt += f"- {dt.date.today().isoformat()} — v{nova} — Pacote gerado com memória atualizada.\n"
    ch.write_text(txt, encoding="utf-8")

    saida = Path(a.saida or Path.cwd() / f"marketing-pro-v{nova}.zip").resolve()
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(dst.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(Path(tmp)))
print(f"Pacote gerado: {saida}  (versão {nova})")
