#!/usr/bin/env python3
"""Gerenciador da memória viva da skill marketing-pro.

Uso:
  memoria.py init                                  # cria ./.marketing-pro/ com cópia da memória
  memoria.py onde                                  # mostra qual pasta de memória está em uso
  memoria.py mostrar                               # imprime perfil + aprendizados
  memoria.py perfil "Campo" "valor"                # define/atualiza um campo do perfil
  memoria.py aprender "texto" --categoria preferencia|resultado|hipotese|mercado [--fonte usuario|dados|pesquisa|inferencia]
  memoria.py campanha "Nome" --canal X --objetivo Y --resultado Z
  memoria.py revisado references/arquivo.md        # renova data de revisão de um playbook
"""
import argparse
import datetime as dt
import difflib
import os
import re
import shutil
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
HOJE = dt.date.today().isoformat()
CATEGORIAS = ["preferencia", "resultado", "hipotese", "mercado"]
ARQS = ["perfil-da-marca.md", "aprendizados.md", "campanhas.md", "changelog.md"]


def pasta_memoria() -> Path:
    env = os.environ.get("MARKETING_PRO_MEMORIA")
    if env:
        return Path(env).expanduser()
    local = Path.cwd() / ".marketing-pro"
    if local.is_dir():
        return local
    return SKILL_DIR / "memoria"


def gravavel(p: Path) -> bool:
    try:
        p.mkdir(parents=True, exist_ok=True)
        t = p / ".teste_escrita"
        t.write_text("ok")
        t.unlink()
        return True
    except OSError:
        return False


def mem(nome: str) -> Path:
    return pasta_memoria() / nome


def log(msg: str):
    f = mem("changelog.md")
    if f.exists():
        with f.open("a", encoding="utf-8") as h:
            h.write(f"- {HOJE} — {msg}\n")


def normalizar(t: str) -> str:
    return re.sub(r"\W+", " ", t.lower()).strip()


def cmd_init(_):
    destino = Path.cwd() / ".marketing-pro"
    destino.mkdir(exist_ok=True)
    for a in ARQS:
        if not (destino / a).exists():
            shutil.copy(SKILL_DIR / "memoria" / a, destino / a)
    print(f"Memória do projeto pronta em {destino}")


def cmd_onde(_):
    p = pasta_memoria()
    print(f"{p}  ({'gravável' if gravavel(p) else 'SOMENTE LEITURA — use scripts/empacotar.py para salvar'})")


def cmd_mostrar(_):
    for a in ["perfil-da-marca.md", "aprendizados.md"]:
        print(mem(a).read_text(encoding="utf-8"))
        print("\n" + "=" * 60 + "\n")


def cmd_perfil(a):
    f = mem("perfil-da-marca.md")
    txt = f.read_text(encoding="utf-8")
    campo = a.campo.strip().rstrip(":")
    padrao = re.compile(rf"^- {re.escape(campo)}:.*$", re.M | re.I)
    linha = f"- {campo}: {a.valor}"
    if padrao.search(txt):
        txt = padrao.sub(lambda _m: linha, txt, count=1)
    else:
        txt = txt.replace("## Metas atuais", f"## Outros\n{linha}\n\n## Metas atuais") if "## Outros" not in txt \
            else txt.replace("## Outros\n", f"## Outros\n{linha}\n")
    txt = re.sub(r"^status:.*$", "status: em uso", txt, flags=re.M)
    txt = re.sub(r"^atualizado_em:.*$", f"atualizado_em: {HOJE}", txt, flags=re.M)
    f.write_text(txt, encoding="utf-8")
    log(f"perfil: {campo} = {a.valor}")
    print(f"Perfil atualizado: {campo}")


def cmd_aprender(a):
    if a.categoria not in CATEGORIAS:
        sys.exit(f"Categoria inválida. Use: {', '.join(CATEGORIAS)}")
    f = mem("aprendizados.md")
    txt = f.read_text(encoding="utf-8")
    existentes = re.findall(r"^- \[[^\]]*\] (.*?)(?: _\(fonte:.*\)_)?$", txt, re.M)
    alvo = normalizar(a.texto)
    for e in existentes:
        if difflib.SequenceMatcher(None, normalizar(e), alvo).ratio() > 0.85:
            print(f"Já existe aprendizado equivalente: {e!r} — nada adicionado.")
            return
    entrada = f"- [{HOJE}] {a.texto} _(fonte: {a.fonte})_"
    cab = f"## {a.categoria}\n"
    if cab not in txt:
        txt += f"\n{cab}"
    txt = txt.replace(cab, cab + entrada + "\n", 1)
    f.write_text(txt, encoding="utf-8")
    log(f"aprendizado ({a.categoria}): {a.texto}")
    print(f"Aprendizado registrado em '{a.categoria}'.")


def cmd_campanha(a):
    f = mem("campanhas.md")
    with f.open("a", encoding="utf-8") as h:
        h.write(f"| {HOJE} | {a.nome} | {a.canal} | {a.objetivo} | {a.resultado} |\n")
    log(f"campanha registrada: {a.nome}")
    print("Campanha registrada.")


def cmd_revisado(a):
    f = (SKILL_DIR / a.arquivo) if not Path(a.arquivo).is_absolute() else Path(a.arquivo)
    txt = f.read_text(encoding="utf-8")
    novo = re.sub(r"^revisado_em:.*$", f"revisado_em: {HOJE}", txt, count=1, flags=re.M)
    f.write_text(novo, encoding="utf-8")
    log(f"playbook revisado: {f.name}")
    print(f"{f.name} marcado como revisado em {HOJE}.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("init").set_defaults(f=cmd_init)
    s.add_parser("onde").set_defaults(f=cmd_onde)
    s.add_parser("mostrar").set_defaults(f=cmd_mostrar)
    x = s.add_parser("perfil"); x.add_argument("campo"); x.add_argument("valor"); x.set_defaults(f=cmd_perfil)
    x = s.add_parser("aprender"); x.add_argument("texto")
    x.add_argument("--categoria", default="hipotese"); x.add_argument("--fonte", default="inferencia")
    x.set_defaults(f=cmd_aprender)
    x = s.add_parser("campanha"); x.add_argument("nome")
    x.add_argument("--canal", default="-"); x.add_argument("--objetivo", default="-"); x.add_argument("--resultado", default="em andamento")
    x.set_defaults(f=cmd_campanha)
    x = s.add_parser("revisado"); x.add_argument("arquivo"); x.set_defaults(f=cmd_revisado)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
