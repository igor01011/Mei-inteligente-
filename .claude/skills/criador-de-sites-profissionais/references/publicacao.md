# Publicação, SEO, rastreamento e LGPD

## Onde publicar

| Situação | Como |
|---|---|
| Mostrar para o usuário aprovar | Artifact privado (claude-artifacts). Chame `guide` (tópico `pages`) antes do primeiro publish da sessão. Use `publish_files` com `index.html` e a pasta `img/`. Republique na mesma artifact a cada ajuste (`slug` + `base_version`). |
| Colocar no ar com URL própria | Netlify (MCP conectado). **Confirme com o usuário antes**: fica público. Consulte `get-netlify-coding-context` e os serviços de deploy/projeto do MCP; para um site estático simples, faça o deploy direto da pasta `sites/<slug>/`. Domínio próprio: o usuário aponta o DNS (registro.br → CNAME para o subdomínio `*.netlify.app` ou usa os nameservers da Netlify). |
| Usuário vai hospedar em outro lugar (Hostinger, Locaweb, GitHub Pages) | Entregue o `index.html` + `img/` com `SendUserFile` e explique: subir para a pasta `public_html` (ou equivalente). |

Não suba o site em serviço que o usuário não pediu e não compartilhe a
artifact; só o usuário muda quem vê.

## SEO básico (o checador cobra)

```html
<html lang="pt-BR">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Resultado ou serviço + cidade/marca (até ~60 caracteres)</title>
<meta name="description" content="Até ~155 caracteres com benefício e chamada.">
<link rel="canonical" href="https://dominio-final/">
<meta property="og:title" content="...">
<meta property="og:description" content="...">
<meta property="og:image" content="https://dominio-final/img/og.jpg"> <!-- 1200×630 -->
<meta property="og:type" content="website">
<meta name="theme-color" content="#cor-de-destaque">
<link rel="icon" href="data:image/svg+xml,...">  <!-- favicon SVG inline -->
```

- Um `h1` por página; `h2` para seções; não pule de `h2` para `h4`.
- `alt` descritivo em toda imagem de conteúdo; `alt=""` nas decorativas.
- Negócio local: JSON-LD `LocalBusiness` (nome, telefone, endereço, área,
  horário, `sameAs` com Instagram). Produto digital: `Product` com `offers`
  (preço, `priceCurrency: "BRL"`) só se o preço for fixo.
- Página de vendas de anúncio pode levar `noindex` se o usuário não quiser
  que apareça no Google.

## Velocidade

- Arquivo HTML idealmente < 100 KB; imagens em WebP/AVIF, largura máxima 1600 px,
  `loading="lazy"` em tudo abaixo da primeira dobra, `width` e `height`
  definidos (evita pulo de layout).
- Máximo 2 fontes, com `preconnect` e `display=swap`.
- Nada de jQuery, bibliotecas de animação ou sliders.
- Para otimizar imagens localmente (se houver Pillow):
  `python3 -c "from PIL import Image; im=Image.open('foto.jpg'); im.thumbnail((1600,1600)); im.save('foto.webp', quality=80)"`

## Rastreamento

- **Pixel da Meta**: código base no `<head>` com o ID do dataset (pegue em
  `ads_get_datasets`); dispare `PageView` em todas as páginas e
  `InitiateCheckout` no clique do botão de compra. `Purchase` fica com o
  checkout (Kiwify já dispara se o pixel estiver configurado no produto —
  confira com `product_get`). Nunca duplique `Purchase`.
- **UTMs**: o botão de compra deve repassar os parâmetros da URL para o link
  do checkout (o template já faz isso com um script de 10 linhas), para a
  Kiwify atribuir a venda ao anúncio certo.
- **Google Analytics / Tag Manager**: só se o usuário passar o ID.

## Links de ação

- WhatsApp: `https://wa.me/55DDDNUMERO?text=` + mensagem com `encodeURIComponent`
  ("Olá! Vi o site e quero um orçamento de ..."). Número só com dígitos.
- Telefone: `tel:+55DDDNUMERO`. E-mail: `mailto:`.
- Checkout: link oficial da Kiwify/Hotmart do produto. Nunca crie formulário
  de cartão no site.

## LGPD e páginas legais

- Formulário que coleta dado pessoal: texto curto dizendo para que serve,
  link para a política de privacidade, consentimento (checkbox não
  pré-marcado) quando o uso for marketing.
- Ofereça gerar `privacidade.html` e `termos.html` simples, com o nome/CNPJ do
  usuário e espaço para revisão — avise que não substituem um advogado.
- Pixel e cookies de terceiros: um aviso de cookies simples, quando o usuário
  usar Pixel/Analytics.
- Rodapé de página de vendas com promessa de resultado: "Os resultados variam
  de pessoa para pessoa e dependem da aplicação do conteúdo." e "Este site não
  faz parte do Facebook ou da Meta Inc." quando o tráfego vier de anúncios.
