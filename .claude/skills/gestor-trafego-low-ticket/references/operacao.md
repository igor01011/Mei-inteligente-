# Operar a conta (Meta Ads e Kiwify pelas ferramentas conectadas)

Use este modo quando o usuário pedir para agir na conta: puxar números, criar,
pausar, duplicar, mudar orçamento, ou cruzar com vendas. Se as ferramentas não
estiverem disponíveis na sessão, entregue o passo a passo para ele fazer no
Gerenciador e diga que não tem acesso.

## Descobrir as ferramentas

Os nomes variam conforme o conector. Procure por eles (com a busca de ferramentas,
se a sessão usar ferramentas adiadas): termos `ads_` para o Meta (ex.:
`ads_get_ad_accounts`, `ads_get_ad_entities`, `ads_insights_performance_trend`,
`ads_create_campaign`, `ads_create_ad_set`, `ads_create_creative`, `ads_create_ad`,
`ads_update_entity`, `ads_duplicate_entity`, `ads_activate_entity`, `ads_get_errors`,
`ads_get_datasets`, `ads_get_dataset_quality`, `ads_library_search`) e os da Kiwify
(ex.: `store_fees`, `products_list`, `product_get`, `sales_dashboard`,
`products_revenue`, `orders_list`, `payment_method_ratio`, `bump_create`,
`offer_create`, `pixel_domains_list`, `product_tracking_update`). Siga a descrição de
cada ferramenta; ela vale mais que esta lista.

## Leitura (pode fazer sem pedir)

1. Conta: se não souber qual, liste as contas de anúncio e pergunte se houver várias.
2. Métricas: puxe campanhas/conjuntos/anúncios do período pedido (padrão: últimos 7
   dias e ontem) com gasto, CPM, CTR, CPC, IC, compras, valor, frequência.
3. Vendas reais: na Kiwify, vendas e receita do mesmo período por produto, taxa de
   bump, formas de pagamento (Pix pendente) e taxas da loja.
4. Pixel: qualidade do dataset/eventos se houver diferença grande entre Meta e Kiwify.
5. Concorrência: a Biblioteca de Anúncios ajuda a achar ângulos que rodam há tempo
   no nicho (anúncio ativo há semanas costuma ser lucrativo).

Depois, analise como em `diagnostico.md`.

## Escrita (sempre com confirmação)

Qualquer ação que gasta dinheiro ou muda o que está no ar precisa do "sim" explícito
do usuário **para aquela ação específica**:

- **Criar**: crie campanhas, conjuntos e anúncios **pausados**. Mostre um resumo
  (nome, objetivo, orçamento diário, público, anúncios, link com UTM) e pergunte se
  pode ativar.
- **Ativar, aumentar orçamento, duplicar para escalar**: mostre o antes e depois e
  o gasto diário resultante; peça confirmação.
- **Pausar**: pode ser proposto em lote com a justificativa por linha; confirme antes.
- **Apagar**: evite; prefira pausar. Só apague com pedido explícito.
- **Kiwify** (bump, oferta, cupom, pixel): mostre o que será criado/alterado e confirme.

Após cada escrita, leia de volta a entidade e confirme o status real ao usuário. Se
der erro, consulte os erros da conta e explique em linguagem simples.

Nunca diga que algo foi feito sem a ferramenta ter confirmado.
