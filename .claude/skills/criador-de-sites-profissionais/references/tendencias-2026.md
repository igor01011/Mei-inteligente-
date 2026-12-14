# O que há de novo em sites (pesquisa de dez/2026)

Pesquisa feita em blogs de design, guias de conversão e documentação de
navegadores. A maioria das fontes é de empresas que vendem ferramentas: os
números são indicativos, não verdade absoluta. Use como cardápio, não como
obrigação; a regra da `design.md` (clareza e consistência primeiro) continua
valendo.

## 1. Design: o que está em alta

| Tendência | O que é | Quando usar | Cuidado |
|---|---|---|---|
| **Reação ao "visual de IA"** | Como ficou fácil gerar site "limpo e competente", isso virou genérico. Quem se destaca usa personalidade: fotos reais, ilustração feita à mão, textura, tipografia marcante. | Sempre que o usuário tiver fotos/marca próprias. | Não é bagunça: personalidade com a mesma disciplina de espaço. |
| **Bento grid** | Grade de blocos de tamanhos diferentes, cada bloco com uma mensagem (estilo tela de apresentação da Apple). | "O que você recebe", benefícios, recursos de serviço. | Máx. 5–7 blocos; no celular vira coluna. |
| **Tipografia grande e cinética** | Títulos enormes, às vezes com leve movimento (palavra que troca, sublinhado que desenha). | Hero de lançamento, portfólio. | Texto real no HTML (não imagem/vídeo); respeite `prefers-reduced-motion`. |
| **Cores mais saturadas ("dopamine")** | Fundos e destaques vivos em vez de cinza+azul. | Nichos jovens, criativos, infantis. | Contraste ≥ 4.5:1; um destaque só por página. |
| **Brutalismo "polido"** | Bordas de 1 px, geometria reta, tipografia crua, poucos efeitos. | Portfólio, marcas autorais, tech. | Evite em página de vendas onde a leitura decide a compra. |
| **Microinterações** | Botão que reage ao toque, check que anima, FAQ que abre suave. | Todo site, com moderação. | 150–250 ms; nada de animação que atrase o clique. |
| **Saindo de moda** | Imagem genérica de IA, scroll-jacking (rolagem sequestrada), carrossel automático, glassmorphism em tudo. | — | Não use. |

## 2. Conversão: os números de referência

- **Celular manda**: ~80% dos visitantes de landing page chegam pelo celular,
  e o celular converte um pouco menos que o desktop — por isso a primeira
  dobra do celular é a parte mais importante do site.
- **Velocidade**: mais da metade dos usuários de celular abandona página que
  demora mais de 3 s. Metas do Google (Core Web Vitals):
  **LCP < 2,5 s** (maior elemento aparece), **INP < 200 ms** (resposta ao
  toque), **CLS < 0,1** (nada pula na tela).
  INP ruim costuma vir de JS pesado em botão e formulário: mantenha o JS mínimo.
- **Área de toque**: botões e links com no mínimo 44–48 px.
- **Formulário**: cada campo além de 3–4 derruba a conversão no celular.
  Nome + e-mail (ou só WhatsApp) é o padrão.
- **Conversão mediana** de landing page dedicada: algo entre ~4% e ~6,6%
  conforme a fonte. Low ticket vindo de anúncio frio costuma ficar abaixo;
  use como régua, não como meta.
- **Personalização por IA** (página que muda por visitante) vale para grandes
  e-commerces; para infoprodutor e MEI é distração. Melhor: **uma página por
  público/anúncio** (título diferente para cada ângulo de anúncio).
- **Teste contínuo**: suba 2 versões de título/hero e compare (os anúncios
  podem apontar para `/a` e `/b`). Não espere a conversão cair para testar.

## 3. Página de vendas de infoproduto (Brasil)

- Estrutura que continua funcionando: headline forte → prova social →
  benefícios → oferta → garantia → checkout simples (Kiwify/Hotmart).
- Métricas para olhar: conversão da página, tempo médio e **saída por bloco**
  (onde as pessoas desistem). Com Microsoft Clarity (grátis) dá para ver mapa
  de calor e gravações — ofereça instalar se o usuário quiser.
- Plataformas já geram página "com IA" a partir da descrição do produto; o
  diferencial está no ajuste fino de copy, prova e design — que é o que esta
  skill entrega.

## 4. SEO em tempos de IA (Google AI Overviews, ChatGPT, etc.)

- Não existe "schema especial para IA". O que ajuda é o de sempre:
  conteúdo claro, títulos bem organizados, listas e tabelas em HTML,
  perguntas respondidas diretamente (FAQ).
- **Negócio local**: dados idênticos em todo lugar (nome, endereço, telefone,
  horário) — site, Google Meu Negócio, Instagram. JSON-LD `LocalBusiness` e
  `FAQPage` continuam úteis. Avaliações recentes no Google pesam.
- **llms.txt**: segundo o próprio Google, não dá vantagem; quase nenhum robô
  lê. Não perca tempo com isso.
- Valide o JSON-LD no Teste de Pesquisa Aprimorada do Google depois de publicar.

## 5. CSS e navegador: recursos novos que podemos usar

Recursos que já funcionam nos navegadores principais (ou quase) e substituem
JavaScript — o site fica mais leve e o INP melhor:

- **View Transitions** (`@view-transition { navigation: auto; }`): transição
  suave entre páginas de um site multipágina, sem framework. Baseline desde
  out/2025.
- **Scroll-driven animations** (`animation-timeline: view()`): animar seções
  ao entrar na tela só com CSS. Chrome, Firefox e Safari 18.2+. Use dentro de
  `@supports (animation-timeline: view())` e com o fallback do template
  (IntersectionObserver) para navegadores antigos.
- **Anchor positioning** (`anchor-name` / `position-anchor`): tooltips e
  menus presos a um elemento sem JS. Baseline desde jan/2026 (Firefox 147);
  alguns sub-recursos ainda variam — teste.
- **`<details name="faq">`**: FAQ em acordeão exclusivo (abre um, fecha os
  outros) sem JS.
- **`:has()`**, **container queries** (`@container`), **`clamp()`**,
  **`text-wrap: balance`** (títulos equilibrados) e **`text-wrap: pretty`**
  (sem palavra sozinha na última linha): todos prontos para usar.
- **`popover`** e **`<dialog>`**: modal e menu do celular nativos.

Na dúvida sobre suporte, confira em web.dev/baseline ou MDN antes de depender
do recurso, e sempre deixe a página funcionar sem ele.

## 6. Ferramentas que o mercado usa (e onde esta skill se encaixa)

- **Construtores com IA** (Wix, Hostinger, Framer, Webflow): site no ar em
  minutos, mas muitos são "template com roupa nova" e prendem o usuário à
  plataforma (mensalidade, exportação limitada).
- **Ferramentas de "vibe coding"** (Lovable, Bolt, v0, Replit, Cursor):
  geram código a partir de conversa; bons para apps, exagero para site simples.
- **Esta skill**: código próprio, leve, sem mensalidade obrigatória, hospedável
  em qualquer lugar (Netlify grátis para site estático), com copy de venda e
  integração Kiwify/Pixel/WhatsApp. Se o usuário já usa uma dessas
  plataformas, entregue a copy e a estrutura para ele montar lá.

## Fontes

- Zoho — landing page design trends: https://www.zoho.com/landingpage/landing-page-design-trends.html
- Muzli — landing page design trends 2026: https://store.muz.li/articles/landing-page-design-trends-2026
- DesignRush — 17 web design trends 2026: https://www.designrush.com/trends/web-design-trends
- Webflow — 8 web design trends 2026: https://webflow.com/blog/web-design-trends-2026
- Bubble — what's in, what's out: https://bubble.io/blog/web-design-trends/
- Netguru — adopt, test or skip: https://www.netguru.com/blog/top-web-design-trends
- FireArt — tactile brutalism: https://fireart.studio/blog/the-best-web-design-trends/
- LanderLab — landing page best practices 2026: https://landerlab.io/blog/landing-page-best-practices
- Thrive Themes — mobile landing page: https://thrivethemes.com/mobile-landing-page-best-practices/
- Sender — landing page statistics: https://sender.net/blog/landing-page-statistics
- Hotmart — página de vendas: https://hotmart.com/pt-br/blog/pagina-de-vendas
- Hotmart — página de vendas com IA: https://hotmart.com/pt-br/blog/criar-pagina-de-vendas-com-ia
- web.dev — Baseline jan/2026: https://web.dev/blog/baseline-digest-jan-2026
- Chrome — scroll-triggered animations: https://developer.chrome.com/blog/scroll-triggered-animations
- WordStream — Google AI search guidelines: https://wordstream.com/blog/google-ai-search-guidelines
- Ryan Robinson — duas formas de vibe code: https://www.ryrob.com/vibe-code-website/
