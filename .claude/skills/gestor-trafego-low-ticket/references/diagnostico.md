# Análise de resultados e diagnóstico

## Passo a passo

1. **Monte o quadro**: para cada linha (campanha, conjunto ou anúncio) organize
   gasto, impressões, CPM, CTR (link), CPC, visualizações da página, IC (iniciar
   finalização), compras, CPA, valor de conversão, ROAS, frequência. Calcule o que
   faltar (CPM = gasto/impr×1000; CTR = cliques/impr; CPA = gasto/compras; ROAS = valor/gasto).
2. **Calcule o CPA de equilíbrio e o alvo** com `scripts/calc_unit_economics.py`.
   Se o usuário não deu bumps/taxas, assuma e diga.
3. **Classifique cada linha** com a tabela de decisão de `planejamento.md` (seção 4),
   respeitando volume mínimo de gasto. Linha com gasto baixo: "aguardar", com o
   valor de gasto em que vai decidir.
4. **Ache a etapa do funil que quebrou** (abaixo) e dê a ação concreta.
5. **Confira os números com as vendas reais**: se tiver Kiwify, compare compras e
   receita do período. Diferença > 20% pede checagem de pixel/CAPI/UTM.

## Referências (Brasil, Meta, low ticket, valores típicos, não leis)

| Métrica | Ruim | OK | Bom |
|---|---|---|---|
| CPM | > R$ 40 | R$ 15–40 | < R$ 15 |
| CTR (link) | < 0,8% | 0,8–1,5% | > 1,5% |
| CPC (link) | > R$ 2,00 | R$ 0,70–2,00 | < R$ 0,70 |
| Visita → IC | < 5% | 5–12% | > 12% |
| IC → compra | < 30% | 30–50% | > 50% |
| Clique → compra | < 1% | 1–3% | > 3% |
| Frequência (7 d) | > 3 | 1,5–3 | < 1,5 |

## Árvore de diagnóstico

- **CPM alto**: público pequeno demais, criativo com baixa qualidade/engajamento,
  nicho competitivo ou época (Black Friday, fim de ano). Ação: abrir público, novos
  criativos, checar classificação de qualidade.
- **CPM ok, CTR baixo**: o criativo não para o dedo ou fala com a pessoa errada.
  Ação: novos ganchos nos 3 primeiros segundos, outro ângulo, formato nativo (UGC).
- **CTR bom, poucas visitas da página** (cliques ≫ visualizações): página lenta ou
  quebrando no celular. Ação: velocidade, testar checkout direto.
- **Visitas ok, pouco IC**: página/oferta não convence ou o criativo promete algo
  que a página não entrega (incongruência). Ação: alinhar promessa, prova, preço
  ancorado, botão acima da dobra.
- **IC ok, poucas compras**: checkout. Pix gerado e não pago (veja a proporção
  por forma de pagamento), cartão recusado, frete/taxa surpresa, checkout longo.
  Ação: recuperação de Pix/carrinho, menos campos, selos, ordem dos bumps.
- **Compras ok, ROAS baixo**: ticket médio baixo. Ação: bump melhor (mais
  complementar, preço menor), upsell, testar preço.
- **Estava bom e piorou**: fadiga (frequência subindo, CTR caindo), aumento brusco
  de orçamento, edição que reiniciou aprendizado, sazonalidade de leilão, pixel caiu.

## Armadilhas que você deve apontar

- Decidir com R$ 10 gastos. Volume pequeno é ruído.
- Olhar ROAS do Meta sem descontar taxas: ROAS 1,5 pode ser prejuízo num low ticket.
- Comparar conjuntos com janelas de atribuição diferentes.
- Pausar a campanha inteira quando só um anúncio está ruim.
- Mexer todo dia em tudo: reinicia aprendizado e impede ler o resultado.

## Formato da análise

1. Veredito em 2–3 linhas (está dando lucro? qual o gargalo principal?)
2. Contas de equilíbrio
3. Tabela por linha: métrica-chave, decisão (escalar / manter / pausar / aguardar), motivo
4. Gargalo do funil e ações em ordem de impacto
5. Quando reavaliar e o que olhar
