# Revisão do Kit MEI 2027 — 12/12/2026

## O que foi revisado e corrigido

### Conteúdo
- **Guia:** novo capítulo "Como usar este guia", aviso sobre o MEI caminhoneiro (INSS de 12%),
  novo trecho "Faturamento não é lucro" e pesquisa nova sobre a LC 238/2026. Os pontos ainda
  em disputa entre as fontes ficaram marcados como **⚠️ Em aberto**: forma de adesão ao perdão,
  data em que o desenquadramento passa a valer acima de 20%, volta ao MEI de quem faturou
  entre R$ 81 mil e R$ 110 mil em 2026, condição orçamentária do teto e 2 empregados.
- **Página de vendas:** a âncora "de R$ 97" virou "Só os bônus somam R$ 97" (soma real dos
  bônus), para não parecer desconto falso.

### Planilha (`planilha-mei-2027.xlsx`)
- **Nova aba Despesas**, com lista de categorias, e **lucro estimado** e **margem** no Painel.
  "Descubra seu lucro de verdade" era um dos ângulos dos concorrentes.
- **Gráfico** do faturamento acumulado comparado ao teto, no Painel.
- Tabela mensal com despesas e lucro mês a mês.
- Recalculada: 5.135 fórmulas, nenhum erro. Testada com 6 meses de dados de exemplo
  (`design/dados-exemplo.json`): as transferências pessoais ficaram fora do faturamento,
  como deveriam.

## O que foi criado

| Arquivo | O que é |
|---|---|
| `entrega/Guia-MEI-2027.pdf` | Guia diagramado: capa, 7 ilustrações, print da planilha, quadros coloridos (14 páginas) |
| `entrega/Bonus-Kit-MEI-2027.pdf` | Os 4 bônus diagramados, com caixas de marcar e recibo pronto para imprimir (5 páginas) |
| `imagens/mockup-kit.png` | Mockup do kit (livro + notebook com a planilha + bônus) |
| `imagens/capa-guia.png`, `imagens/capa-bonus.png` | Capas |
| `imagens/planilha-painel.png` | Print do Painel com dados de exemplo |
| `imagens/anuncio-a1.png` … `anuncio-a6.png` | Artes dos anúncios A1 a A6 (1080×1350, feed) |
| `imagens/stories-s1.png` | Arte para stories/reels (1080×1920) |
| `pagina/index.html` + `pagina/img/` | Página de vendas pronta para publicar (Netlify), testada no computador e no celular |
| `design/` | Fontes de tudo (HTML/CSS/Python). Mudou o guia? Rode `python3 build_guia.py` e `node render.js pdf guia.html ../entrega/Guia-MEI-2027.pdf` |

## Ainda falta (depende de vocês)
- [ ] Revisão do guia por um contador
- [ ] Trocar `#comprar` na `pagina/index.html` pelo link de checkout da Kiwify (aparece 3 vezes)
- [ ] Publicar a página com domínio próprio
- [ ] Depoimentos reais, quando houver (a página não tem nenhum inventado)
- [ ] Testar a planilha no Google Planilhas
