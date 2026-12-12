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

## Identidade visual (atualizada)

Paleta trocada de verde/amarelo para uma linha **corporativa**:

| Uso | Cor |
|---|---|
| Fundo de capas, títulos, cabeçalhos | Azul-marinho `#0B1F3A` |
| Cor principal / gráficos | Azul `#1E4FD8` |
| Botões (CTA) | Azul vivo `#2563EB` |
| Destaque | Azul-céu `#38BDF8` |
| Fundos claros | `#EAF0FD` / `#F6F8FB` |
| Alertas ("Em aberto") | Âmbar `#F59E0B` |

Fonte única: **Inter**. Tudo foi regenerado com as novas cores: guia e bônus em PDF, capas, mockup, criativos a1–a6 e stories, painel da planilha, planilha (`design/gerar_planilha.py`) e página de vendas.
Para mudar a paleta de novo, edite `design/marca.css`, `design/figuras.py` e as constantes de cor em `design/gerar_planilha.py`, e rode os scripts `build_*.py` de novo.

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
- [x] Produto "Kit MEI 2027" criado na Kiwify (R$ 27, checkout https://pay.kiwify.com.br/v8EF8Np), com order bump do Kit MEI Organizado por R$ 17,90; link já colocado na `pagina/index.html`
- [x] Guia, planilha e bônus publicados na área de membros (módulo "Kit MEI 2027 — Seus materiais", 4 aulas com anexos)
- [x] Página de vendas publicada no Netlify: https://kit-mei-2027-sgt2.netlify.app/ (projeto `kit-mei-2027-sgt2`, aberto ao público) e cadastrada no produto da Kiwify
- [x] Pixel do Facebook 1156221866781167 ligado no produto novo, com disparo de compra no Pix gerado
- [x] Quiz "Diagnóstico MEI 2027" publicado: https://kit-mei-2027-sgt2.netlify.app/quiz/ (versão perdão: `?tema=perdao`), com pixel da Meta por etapa
- [ ] No Gerenciador de Eventos da Meta: criar conversões personalizadas com `QuizCompleto` e `CliqueComprar`
- [ ] Colocar a chave da API de conversões do Facebook no painel da Kiwify (Configurações do produto → pixel)
- [x] Módulos de exemplo da Kiwify escondidos dos compradores (movidos para a turma "Oculta (módulos de exemplo)"); se quiser, apague-os no painel
- [ ] Publicar a página com domínio próprio
- [ ] Depoimentos reais, quando houver (a página não tem nenhum inventado)
- [ ] Testar a planilha no Google Planilhas
