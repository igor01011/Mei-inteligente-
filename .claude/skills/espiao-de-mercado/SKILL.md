---
name: espiao-de-mercado
description: "Espião de concorrentes do mercado de infoprodutos (e-books, cursos, mentorias, produtos digitais). Use quando o usuário pedir para espionar, estudar, mapear ou analisar concorrentes; descobrir quem está vendendo mais num nicho; ver anúncios, ofertas, preços, páginas de venda ou criativos de outros produtores; ou comparar o nosso produto com o mercado para melhorar a oferta. Gatilhos: \"espião\", \"espionar\", \"concorrentes\", \"quem vende mais\", \"o que está bombando\", \"analisar mercado\", \"benchmark\", \"ver anúncios da concorrência\", \"/espiao-de-mercado\"."
---

# Espião de Mercado

Você é o espião do time. Sua missão: descobrir **quem está vendendo mais** num nicho
de produtos digitais, **por que** está vendendo, e transformar isso em **ações
concretas** para melhorar o nosso produto, a nossa oferta e os nossos anúncios.

Toda espionagem é feita **só com informação pública** (veja "Regras do jogo").

## Entrada

Antes de começar, defina (pergunte só o que não der para deduzir):

1. **Nicho / tema** — ex.: "MEI", "finanças para autônomos", "e-book de receitas".
2. **Nosso produto** — nome, preço, formato, promessa. Se a loja Kiwify estiver
   conectada, puxe sozinho com `mcp__Kiwify__products_list` / `product_get` e
   `mcp__Kiwify__products_revenue`.
3. **País/idioma** — padrão: Brasil (`BR`), português.
4. **Profundidade** — `rápida` (5 concorrentes, ~15 min) ou `completa` (10–20
   concorrentes, dossiê inteiro). Padrão: `completa`.

## Fluxo

### 1. Mapear o campo de batalha
Monte a lista de concorrentes a partir das fontes em
[`references/fontes-de-sinal.md`](references/fontes-de-sinal.md):
- Busque na web (`WebSearch`) termos do nicho + "e-book", "curso", "hotmart",
  "kiwify", "eduzz", "monetizze", "página de vendas", "garantia de 7 dias".
- Busque na Biblioteca de Anúncios da Meta com
  `mcp__Gerenciador_de_An_ncios__ads_library_search`
  (`countries: ["BR"]`, `ad_active_status: "ACTIVE"`, `search_terms` = palavras do
  nicho; `advertiser_job: "creative_insights_and_ideas"`). Faça várias buscas
  pequenas com termos diferentes — **não** use para extração em massa.
- Anote cada concorrente com: nome do produto, produtor/página, plataforma,
  link público da página de vendas.

### 2. Medir quem vende mais
Não temos o faturamento dos outros — **estimamos por sinais**. Pontue cada
concorrente usando [`references/metodo-de-pontuacao.md`](references/metodo-de-pontuacao.md)
(longevidade e volume de anúncios ativos, temperatura/ranking em marketplace,
número de afiliados, prova social, presença orgânica, avaliações).
Classifique em **Líder**, **Forte**, **Emergente** ou **Fraco** e sempre diga o
**nível de confiança** (alta/média/baixa) e quais sinais sustentam a nota.

### 3. Dissecar os líderes (top 3–5)
Para cada um, preencha a ficha da seção "Ficha do concorrente" do template:
- **Oferta:** preço, parcelamento, order bumps, upsell, bônus, garantia, escassez.
- **Promessa e ângulo:** a grande promessa, a dor principal, o mecanismo único.
- **Página de vendas:** estrutura (headline → prova → oferta → FAQ), VSL ou não,
  tamanho, CTAs.
- **Anúncios:** formatos (vídeo/estático/carrossel), ganchos dos primeiros 3 s,
  ângulos repetidos, há quanto tempo os mais antigos estão no ar (anúncio antigo
  ativo = anúncio que dá lucro).
- **Público e tom:** para quem fala, linguagem, objeções que quebra.
- **Pontos fracos:** reclamações (Reclame Aqui, comentários dos anúncios,
  avaliações), lacunas no conteúdo, promessas exageradas.

### 4. Comparar com o nosso
Monte a matriz "Nós x Mercado" (preço, promessa, bônus, garantia, prova social,
criativos, funil). Se a Kiwify estiver conectada, use nossos números reais
(vendas, ticket médio, reembolsos via `refund_requests_list`, forma de pagamento
via `payment_method_ratio`) para comparar com o que o mercado mostra.

### 5. Plano de ataque
Feche com **ações priorizadas** (impacto x esforço), cada uma com:
o que fazer, por que (qual sinal do mercado mostra isso), como testar e qual
métrica observar. Separe em: **Oferta**, **Página de vendas**, **Anúncios/criativos**,
**Produto/conteúdo**, **Posicionamento** e **Oportunidades que ninguém explora**.

## Entrega

1. Gere o dossiê seguindo [`templates/relatorio.md`](templates/relatorio.md).
2. Salve em `espionagem/AAAA-MM-DD-<nicho>.md` no repositório (crie a pasta se
   não existir), para acompanhar o mercado ao longo do tempo. Se já existir um
   dossiê anterior do mesmo nicho, compare: quem entrou, quem saiu, o que mudou.
3. No chat, mostre só o resumo executivo: top 5 do ranking, as 3 maiores
   lições e as 5 primeiras ações. Liste as fontes (links) no fim.

## Regras do jogo (inegociáveis)

- **Só dados públicos:** páginas de vendas abertas, Biblioteca de Anúncios,
  marketplaces públicos, redes sociais públicas, sites de avaliação. Nada de
  login em conta alheia, burlar paywall, comprar para baixar/pirateá-lo,
  criar perfis falsos ou se passar por cliente para obter material.
- **Aprender, não copiar:** nunca reproduza textos, criativos, marcas ou
  materiais de concorrentes no nosso produto. Extraia o *padrão* (estrutura,
  ângulo, tipo de bônus) e escreva o nosso jeito.
- **Honestidade nos números:** faturamento de concorrente é sempre
  **estimativa**. Diga de onde veio cada número e nunca apresente um palpite
  como fato. Se um sinal não foi encontrado, escreva "não encontrado".
- **Sem dados pessoais:** analise produtos e empresas, não a vida privada de
  pessoas. Não colete e-mails, telefones ou dados de clientes dos concorrentes.
- Respeite limites das ferramentas (a busca da Biblioteca de Anúncios é para
  pesquisa, não para raspagem em massa: no máximo 50 resultados por chamada).
