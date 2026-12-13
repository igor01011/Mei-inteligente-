# Fontes de sinal — onde espionar

Para cada fonte: o que ela revela e como usar. Sempre registre o link e a data
da coleta no dossiê.

## Anúncios (o sinal mais forte de que algo vende)

| Fonte | Como acessar | O que revela |
|---|---|---|
| **Biblioteca de Anúncios da Meta** (Facebook/Instagram) | `mcp__Gerenciador_de_An_ncios__ads_library_search` com `countries: ["BR"]`, `ad_active_status: "ACTIVE"`; depois filtre por `page_ids` de um concorrente | Quantos anúncios ativos, desde quando (data de criação), textos, formatos, link de destino (página de vendas), `ad_snapshot_url` para ver o criativo |
| **TikTok Creative Center / Top Ads** | `WebSearch` + leitura da página pública (agente `web-fetch`) | Anúncios em alta por região/setor, ganchos e formatos |
| **Google Ads Transparency Center** | `WebSearch` "adstransparency.google.com <anunciante>" | Se o concorrente anuncia em Google/YouTube e com que criativos |
| **YouTube** | `WebSearch` com `site:youtube.com` | VSLs, conteúdo orgânico, número de views/inscritos |

Regras de leitura:
- Anúncio **ativo há 30+ dias** = provavelmente lucrativo (ninguém paga anúncio que dá prejuízo por meses).
- **Muitas variações do mesmo ângulo** = ângulo vencedor sendo escalado.
- **Vários anunciantes diferentes levando para a mesma página** = forte rede de afiliados.

## Marketplaces de infoprodutos

| Fonte | O que revela |
|---|---|
| **Hotmart** (mercado/marketplace e página de afiliação) | "Temperatura" do produto, avaliação, nº de avaliações, comissão de afiliado, preço |
| **Kiwify** (páginas de checkout/vendas públicas) | Preço, parcelamento, order bumps visíveis no checkout, garantia |
| **Eduzz / Monetizze / Braip / Ticto** | Vitrines e rankings públicos de produtos para afiliados |
| **Amazon Kindle (Mais vendidos)** | Ranking de e-books por categoria, nº de avaliações, preço |
| **Udemy** | Nº de alunos e avaliações por curso no tema |

## Prova social e reputação

| Fonte | O que revela |
|---|---|
| **Reclame Aqui** | Volume de reclamações (volume alto = volume alto de vendas), principais queixas = pontos fracos a explorar |
| **Comentários dos anúncios e posts** | Objeções reais do público, dúvidas, elogios |
| **Instagram / TikTok / YouTube do produtor** | Seguidores, engajamento, frequência, conteúdo que mais performa |
| **Depoimentos na página de vendas** | Quantidade e tipo de resultado prometido |

## Demanda e tendência

| Fonte | O que revela |
|---|---|
| **Google Trends** (via `WebSearch`/leitura pública) | Se o tema está subindo ou caindo, sazonalidade |
| **Autocomplete / "As pessoas também perguntam"** | Dúvidas reais que o produto deve responder |
| **Fóruns e grupos públicos** (Reddit, Quora, comunidades abertas) | Dores, linguagem do público |

## Nossos próprios dados (para comparar)

Se a Kiwify estiver conectada: `products_list`, `product_get`, `products_revenue`,
`sales_dashboard`, `refund_requests_list`, `payment_method_ratio`,
`coupons_revenue`, `affiliates_list`. Se a conta Meta estiver conectada:
`ads_get_ad_entities` e `ads_insights_performance_vs_peers` para comparar nossos
anúncios com o mercado.
