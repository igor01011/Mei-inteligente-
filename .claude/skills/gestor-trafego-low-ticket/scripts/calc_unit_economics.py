#!/usr/bin/env python3
"""Calcula a economia unitária de uma oferta low ticket.

Exemplo:
  python calc_unit_economics.py --preco 27 --bump 9.90:0.30 --bump 14.90:0.15 \
      --upsell 47:0.08 --taxa-pct 8.99 --taxa-fixa 2.49 --imposto-pct 6 \
      --margem-alvo 20 --cpa-atual 24

--bump e --upsell: PRECO:TAXA_DE_CONVERSAO (0.30 = 30% dos compradores levam).
Taxas da plataforma são aplicadas a cada transação: o produto principal com
bumps é uma transação; cada upsell aceito é outra.
"""
import argparse


def par(texto):
    preco, taxa = texto.split(":")
    taxa = float(taxa)
    if taxa > 1:
        taxa /= 100
    return float(preco.replace(",", ".")), taxa


def brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--preco", type=float, required=True, help="preço do produto principal")
    p.add_argument("--bump", type=par, action="append", default=[], help="PRECO:TAXA de um order bump")
    p.add_argument("--upsell", type=par, action="append", default=[], help="PRECO:TAXA de um upsell/downsell")
    p.add_argument("--taxa-pct", type=float, default=8.99, help="taxa percentual da plataforma (padrão 8.99)")
    p.add_argument("--taxa-fixa", type=float, default=2.49, help="taxa fixa por transação (padrão 2.49)")
    p.add_argument("--imposto-pct", type=float, default=6.0, help="imposto sobre a receita (padrão 6; MEI: use 0)")
    p.add_argument("--imposto-anuncio-pct", type=float, default=12.15,
                   help="imposto que o Meta cobra por cima do gasto com anúncios no Brasil (padrão 12.15; confira na fatura, use 0 se não for cobrado)")
    p.add_argument("--custo-extra", type=float, default=0.0, help="outros custos por venda (entrega, ferramentas)")
    p.add_argument("--margem-alvo", type=float, default=20.0, help="margem de lucro desejada em % da receita bruta")
    p.add_argument("--cpa-atual", type=float, help="CPA atual para comparar")
    a = p.parse_args()

    tp = a.taxa_pct / 100
    imp = a.imposto_pct / 100

    bump_bruto = sum(pr * tx for pr, tx in a.bump)
    pedido_bruto = a.preco + bump_bruto
    ups_bruto = sum(pr * tx for pr, tx in a.upsell)
    ticket = pedido_bruto + ups_bruto

    taxas = pedido_bruto * tp + a.taxa_fixa
    taxas += sum((pr * tp + a.taxa_fixa) * tx for pr, tx in a.upsell)
    impostos = ticket * imp
    liquido = ticket - taxas - impostos - a.custo_extra

    # O Gerenciador mostra o gasto sem o imposto sobre anúncios; a fatura cobra com ele.
    # Os CPAs abaixo são no número que aparece no Gerenciador.
    fator_ads = 1 + a.imposto_anuncio_pct / 100
    cpa_eq = liquido / fator_ads
    roas_eq = ticket / cpa_eq if cpa_eq > 0 else float("inf")
    cpa_alvo = (liquido - ticket * a.margem_alvo / 100) / fator_ads
    roas_alvo = ticket / cpa_alvo if cpa_alvo > 0 else float("inf")

    print("=== Economia unitária (por compra do produto principal) ===")
    print(f"Produto principal:         {brl(a.preco)}")
    for pr, tx in a.bump:
        print(f"  bump {brl(pr)} x {tx:.0%}:     +{brl(pr * tx)}")
    for pr, tx in a.upsell:
        print(f"  upsell {brl(pr)} x {tx:.0%}:   +{brl(pr * tx)}")
    print(f"Ticket médio bruto:        {brl(ticket)}")
    print(f"Taxas da plataforma:       -{brl(taxas)}")
    print(f"Impostos:                  -{brl(impostos)}")
    if a.custo_extra:
        print(f"Custos extras:             -{brl(a.custo_extra)}")
    print(f"Receita líquida por venda: {brl(liquido)}")
    print()
    print(f"(CPAs e ROAS como aparecem no Gerenciador, já contando {a.imposto_anuncio_pct:g}% de imposto sobre o gasto)")
    print(f"CPA de equilíbrio:         {brl(cpa_eq)}   (ROAS de equilíbrio {roas_eq:.2f})")
    if cpa_alvo > 0:
        print(f"CPA alvo ({a.margem_alvo:.0f}% de margem):   {brl(cpa_alvo)}   (ROAS alvo {roas_alvo:.2f})")
    else:
        print(f"CPA alvo ({a.margem_alvo:.0f}% de margem):   impossível: a margem pedida é maior que a líquida")
    print(f"Corte de teste (2x CPA alvo sem compra): {brl(max(cpa_alvo, 0) * 2)}")
    if a.cpa_atual:
        lucro = liquido - a.cpa_atual * fator_ads
        status = "LUCRO" if lucro > 0 else "PREJUÍZO"
        print()
        print(f"CPA atual {brl(a.cpa_atual)} -> {status} de {brl(abs(lucro))} por venda "
              f"(ROAS {ticket / a.cpa_atual:.2f})")


if __name__ == "__main__":
    main()
