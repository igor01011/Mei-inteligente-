#!/usr/bin/env python3
"""Calculadora de métricas de marketing. Todas as moedas em R$ (ou a moeda informada).

Exemplos:
  calc_metricas.py unitario --investimento 5000 --clientes 40 --receita 18000
  calc_metricas.py ltv --ticket 197 --compras-ano 4 --margem 0.6 --anos 2
  calc_metricas.py ltv --mensalidade 99 --churn 0.05 --margem 0.8
  calc_metricas.py equilibrio --ticket 497 --margem 0.7          # ROAS e CPA máximos
  calc_metricas.py funil --meta-vendas 50 --conv-lp 0.25 --conv-venda 0.04 --ctr 0.012 --cpm 25
  calc_metricas.py anuncio --gasto 1200 --impressoes 80000 --cliques 960 --conversoes 30 --receita 5400
  calc_metricas.py email --enviados 10000 --aberturas 2600 --cliques 310 --vendas 12 --descadastros 25
"""
import argparse


def brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def num(v, casas=0):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(v):
    return f"{v*100:.2f}%".replace(".", ",")


def unitario(a):
    cac = a.investimento / a.clientes
    print(f"CAC: {brl(cac)}")
    if a.receita:
        print(f"ROAS: {num(a.receita/a.investimento, 2)}x | ROI: {pct((a.receita-a.investimento)/a.investimento)}")
        print(f"Ticket médio: {brl(a.receita/a.clientes)}")


def ltv(a):
    if a.mensalidade:
        vida = 1 / a.churn
        valor = a.mensalidade * vida * a.margem
        print(f"Vida média: {num(vida, 1)} meses | LTV (margem): {brl(valor)}")
    else:
        valor = a.ticket * a.compras_ano * a.anos * a.margem
        print(f"LTV (margem): {brl(valor)}")
    if a.cac:
        r = valor / a.cac
        print(f"LTV/CAC: {num(r, 2)} → {'saudável (≥3)' if r >= 3 else 'atenção (<3)'}")
    print(f"CAC máximo para LTV/CAC=3: {brl(valor/3)}")


def equilibrio(a):
    lucro_bruto = a.ticket * a.margem
    print(f"CPA de equilíbrio (lucro zero na 1ª venda): {brl(lucro_bruto)}")
    print(f"ROAS de equilíbrio: {num(1/a.margem, 2)}x")
    if a.lucro_alvo:
        print(f"CPA para lucro de {pct(a.lucro_alvo)} sobre receita: {brl(a.ticket*(a.margem-a.lucro_alvo))}")


def funil(a):
    leads = a.meta_vendas / a.conv_venda
    visitas = leads / a.conv_lp
    print(f"Leads/visitas necessários: {num(leads)} leads ← {num(visitas)} visitas na página")
    if a.ctr and a.cpm:
        imp = visitas / a.ctr
        custo = imp / 1000 * a.cpm
        print(f"Impressões: {num(imp)} | Investimento estimado: {brl(custo)} | CPL: {brl(custo/leads)} | CPA: {brl(custo/a.meta_vendas)}")


def anuncio(a):
    print(f"CPM: {brl(a.gasto/a.impressoes*1000)} | CTR: {pct(a.cliques/a.impressoes)} | CPC: {brl(a.gasto/a.cliques)}")
    if a.conversoes:
        print(f"Taxa de conversão (clique→conv): {pct(a.conversoes/a.cliques)} | CPA: {brl(a.gasto/a.conversoes)}")
    if a.receita:
        print(f"ROAS: {num(a.receita/a.gasto, 2)}x")


def email(a):
    print(f"Abertura: {pct(a.aberturas/a.enviados)} | CTR: {pct(a.cliques/a.enviados)} | CTOR: {pct(a.cliques/a.aberturas)}")
    if a.vendas:
        print(f"Conversão por clique: {pct(a.vendas/a.cliques)}")
    if a.descadastros:
        print(f"Descadastro: {pct(a.descadastros/a.enviados)}")


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="c", required=True)
x = s.add_parser("unitario"); x.add_argument("--investimento", type=float, required=True)
x.add_argument("--clientes", type=float, required=True); x.add_argument("--receita", type=float); x.set_defaults(f=unitario)
x = s.add_parser("ltv"); [x.add_argument(n, type=float) for n in ["--ticket", "--mensalidade", "--churn", "--cac"]]
x.add_argument("--compras-ano", type=float, default=1); x.add_argument("--anos", type=float, default=1)
x.add_argument("--margem", type=float, default=1); x.set_defaults(f=ltv)
x = s.add_parser("equilibrio"); x.add_argument("--ticket", type=float, required=True)
x.add_argument("--margem", type=float, required=True); x.add_argument("--lucro-alvo", type=float); x.set_defaults(f=equilibrio)
x = s.add_parser("funil"); x.add_argument("--meta-vendas", type=float, required=True)
x.add_argument("--conv-lp", type=float, required=True); x.add_argument("--conv-venda", type=float, required=True)
x.add_argument("--ctr", type=float); x.add_argument("--cpm", type=float); x.set_defaults(f=funil)
x = s.add_parser("anuncio"); [x.add_argument(n, type=float, required=True) for n in ["--gasto", "--impressoes", "--cliques"]]
x.add_argument("--conversoes", type=float); x.add_argument("--receita", type=float); x.set_defaults(f=anuncio)
x = s.add_parser("email"); [x.add_argument(n, type=float, required=True) for n in ["--enviados", "--aberturas", "--cliques"]]
x.add_argument("--vendas", type=float); x.add_argument("--descadastros", type=float); x.set_defaults(f=email)
a = p.parse_args(); a.f(a)
