# Design: como fazer parecer de agência

## Princípios

1. **Hierarquia clara** — em 3 segundos a pessoa entende: o que é, para quem,
   o que fazer. Um `h1` grande, um subtítulo, um botão que salta.
2. **Espaço em branco é luxo** — seções com respiro (padding vertical 72–120 px
   no desktop, 56–72 px no celular). Site barato é site apertado.
3. **Consistência > criatividade** — mesma escala de espaço, mesmos raios de
   borda, mesma sombra, mesmos tamanhos de texto em tudo.
4. **Uma cor de destaque** — usada só em botões, links e pequenos detalhes.
   Se tudo é destaque, nada é.
5. **Largura de leitura** — parágrafos com até ~65 caracteres por linha
   (`max-width: 65ch`). Texto longo alinhado à esquerda, nunca centralizado.
6. **Ritmo** — alterne o fundo das seções (claro / levemente tingido / escuro
   para a oferta) para a página ter capítulos.

## Tokens (já no `templates/base.html`)

- Espaço: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 px (`--s-1` … `--s-10`).
- Texto: base 17–18 px no celular; títulos com `clamp()` para escalar:
  `h1` ~ `clamp(2.2rem, 5vw + 1rem, 4rem)`, `h2` ~ `clamp(1.7rem, 3vw + 1rem, 2.75rem)`.
- Altura de linha: 1.6 no texto, 1.1–1.2 nos títulos. Títulos com
  `letter-spacing: -0.02em` ficam mais "editoriais".
- Raio: escolha um (6, 12 ou 20 px) e use em tudo; botões podem ser pílula.
- Sombra: uma só, suave (`0 10px 30px -12px rgb(0 0 0 / .18)`).
- Contraste: texto ≥ 4.5:1 sobre o fundo; texto do botão ≥ 4.5:1 sobre a cor
  do botão. O checador mede os tokens.

## Fontes

Use no máximo 2 famílias, carregadas do Google Fonts com `display=swap` e
`preconnect`, ou pilha de sistema se a velocidade for prioridade. Pares que
funcionam:

| Clima | Título | Texto |
|---|---|---|
| Moderno, confiável | Inter Tight 700 | Inter 400 |
| Editorial, premium | Fraunces 600 | Inter 400 |
| Amigável, acessível | Plus Jakarta Sans 800 | Plus Jakarta Sans 400 |
| Forte, direto (vendas) | Archivo 800 | Archivo 400 |
| Elegante (beleza, moda) | Playfair Display 600 | DM Sans 400 |
| Técnico, tech | Space Grotesk 700 | IBM Plex Sans 400 |

## Direções visuais prontas

Escolha uma e diga ao usuário qual escolheu. Cores em HSL facilitam ajustes.

1. **Clean confiável** (finanças, MEI, serviços, B2B)
   fundo `#ffffff`, seção alternada `#f5f7fa`, texto `#0f172a`,
   texto suave `#475569`, destaque `#1d4ed8`, sucesso `#15803d`.
2. **Escuro premium** (cursos high ticket, tech, mentoria)
   fundo `#0b0d12`, superfície `#151923`, texto `#f1f5f9`, suave `#94a3b8`,
   destaque `#a3e635` ou `#f59e0b`. Use com moderação de brilho.
3. **Quente acolhedor** (culinária, maternidade, artesanato, bem-estar)
   fundo `#fffaf3`, alternado `#fbefe1`, texto `#2b1d12`, suave `#6b5443`,
   destaque `#c2410c`.
4. **Verde natural** (saúde permitida, sustentabilidade, agro, pets)
   fundo `#fbfdf9`, alternado `#eef5ea`, texto `#13230f`, suave `#4b5d45`,
   destaque `#15803d`.
5. **Rosa sofisticado** (beleza, estética, moda)
   fundo `#fffafb`, alternado `#fbeef1`, texto `#2a1418`, suave `#6e4b52`,
   destaque `#be185d`.
6. **Contraste vendas** (low ticket, lançamento)
   fundo `#ffffff`, faixa escura `#111827`, texto `#111827`,
   destaque `#16a34a` (botão verde funciona bem em checkout) e um amarelo
   `#facc15` só para marca-texto em palavras-chave.

Com marca do usuário: tire o destaque da cor principal do logo, gere o tom
claro para o fundo alternado (mesmo matiz, saturação baixa, luminosidade
~96%) e confira contraste.

## Componentes que dão acabamento

- **Botão**: altura ≥ 52 px no celular, texto em peso 700, ícone de seta,
  estado `:hover` e `:focus-visible`, largura total no celular.
- **Mockup de e-book em CSS**: retângulo com `aspect-ratio: 3/4`, gradiente
  sutil, título dentro, sombra e leve `rotate(-4deg)`; ou capa real do usuário.
- **Selo/etiqueta**: pílula pequena acima do `h1` ("Novo · 2027", "Para MEI").
- **Lista com check**: ícone SVG inline na cor de destaque, não emoji.
- **Card de oferta**: borda de 2 px na cor de destaque, fundo branco sobre
  seção escura, preço grande, parcelamento menor, selos de pagamento.
- **Depoimento**: aspas grandes discretas, texto, foto redonda 48 px, nome e
  contexto ("MEI de confeitaria, SP").
- **FAQ**: `<details><summary>` com ícone `+` que gira; acessível sem JS.
- **WhatsApp flutuante**: canto inferior direito, 56 px, só em sites
  institucionais e de serviço (em página de vendas compete com o botão de
  compra — não use).

## Movimento (pouco)

Só `transition` de 150–250 ms em hover/foco e um fade-up suave das seções com
`IntersectionObserver`, desligado em `prefers-reduced-motion`. Nada de
carrossel automático, parallax pesado ou contador piscando.

## Cara de "site de IA" — evite

- Gradiente roxo/azul em fundo, botão e título ao mesmo tempo.
- Emoji abrindo todo título ou item de lista.
- Grade 3×3 de cards iguais com ícone + título + 2 linhas genéricas.
- Frases vazias: "Transforme sua vida", "Soluções inovadoras", "Leve seu
  negócio ao próximo nível".
- Tudo centralizado, inclusive parágrafos longos.
- Fotos de banco com pessoas sorrindo para o notebook.
- Sombras fortes e bordas arredondadas diferentes em cada componente.
- Glassmorphism/blur por toda a página.

## Responsivo

- Breakpoints: projete em 390 px; ajuste em 768 px e 1100 px.
- Contêiner: `width: min(1120px, 100% - 2rem)`.
- Grid: `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))`.
- Hero em 2 colunas só a partir de 900 px; no celular o visual vai embaixo
  do botão (o botão precisa aparecer sem rolar).
- Teste textos longos em português: palavras como "responsabilidades" quebram
  layout em 320 px — use `overflow-wrap: anywhere` nos títulos.
