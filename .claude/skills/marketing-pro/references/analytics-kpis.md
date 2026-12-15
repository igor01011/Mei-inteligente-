revisado_em: 2026-12-11
validade_dias: 365

# Analytics, KPIs e Relatórios

## KPIs por objetivo
| Objetivo | KPI principal | KPIs de apoio |
|---|---|---|
| Receita | receita atribuída, ROAS/MER | CPA, ticket médio, taxa de conversão |
| Aquisição | novos clientes, CAC | CPL, taxa lead→cliente |
| Leads B2B | SQLs, pipeline gerado | CPL, taxa MQL→SQL, ciclo de venda |
| Retenção | churn, recompra, LTV | NPS, frequência de compra |
| Marca | busca de marca, alcance qualificado | share of voice, menções, tráfego direto |

**MER (Marketing Efficiency Ratio)** = receita total ÷ investimento total em marketing. Útil quando a atribuição por plataforma é imprecisa (sempre é, em algum grau).

## Fórmulas (use `scripts/calc_metricas.py`)
- CAC = investimento em aquisição ÷ novos clientes
- LTV = ticket × frequência × tempo de vida × margem (ou mensalidade × margem ÷ churn mensal)
- LTV/CAC saudável: ≥ 3; payback do CAC: idealmente < 12 meses
- ROAS = receita ÷ gasto em anúncios; ROAS de equilíbrio = 1 ÷ margem
- CTR = cliques ÷ impressões; CPM = gasto ÷ impressões × 1000; CPC = gasto ÷ cliques
- Taxa de conversão = conversões ÷ visitantes (ou cliques)

## Atribuição
Plataformas tendem a superestimar seus próprios resultados (cada uma "assume" a venda). Use: UTMs consistentes + GA4 + dados do CRM/checkout + pergunta "Como nos conheceu?" no formulário/checkout. Para decisões de verba, triangule (plataforma, GA4, MER) e faça testes de incremento quando possível (pausar canal em uma região/período).

## Relatório (use `templates/relatorio-resultados.md`)
Estrutura: resumo executivo (3 linhas: resultado vs meta, principal causa, principal ação) → KPIs com variação vs período anterior e vs meta → o que funcionou / não funcionou e por quê → aprendizados → próximos passos com responsáveis.
Regras: comparar sempre com algo (meta, período anterior, mesmo período do ano anterior); separar fato de hipótese; terminar com decisões, não só números.
Ao analisar dados colados pelo usuário, registre os aprendizados relevantes na memória (`--categoria resultado --fonte dados`).

## Dashboards
Para dashboards ou gráficos, use a skill de visualização de dados se disponível. Mínimo: KPI principal com meta, tendência semanal, funil por etapa, desempenho por canal e por criativo.
