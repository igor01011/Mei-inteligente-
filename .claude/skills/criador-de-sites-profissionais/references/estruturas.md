# Blueprints de página

Cada blueprint é a ordem das seções, o objetivo de cada uma e um exemplo de copy.
Corte seções que não tenham conteúdo real; nunca encha com texto genérico.

---

## §1. Página de vendas longa (curso, mentoria, produto acima de ~R$ 97)

1. **Barra de topo** (opcional) — urgência real ou garantia: "Garantia de 7 dias
   ou seu dinheiro de volta". Só use prazo se existir de verdade.
2. **Hero (primeira dobra)** — tudo que importa sem rolar no celular:
   - Pré-título com o público: "Para MEI que fatura até R$ 81 mil por ano"
   - `h1` com o resultado: "Organize as finanças do seu MEI em 1 fim de semana"
   - Subtítulo com o como + objeção principal: "Um método em planilha, sem
     precisar entender de contabilidade."
   - Botão principal + microtexto ("Acesso imediato · Pix ou cartão em 12x")
   - Visual do produto (mockup) à direita no desktop, abaixo do texto no celular.
3. **Dor / identificação** — 3–5 situações que o público vive, em frases que
   ele falaria. "Você mistura a conta da empresa com a pessoal e no fim do mês
   não sabe se teve lucro?"
4. **Virada / mecanismo** — por que as tentativas anteriores falharam e o que
   este método faz diferente (nome do método, se houver).
5. **O que você recebe** — módulos/capítulos com benefício em cada um, não só
   o título. Mostre bônus separados, com valor só se o valor for real.
6. **Para quem é / para quem não é** — duas colunas. Aumenta confiança.
7. **Prova** — depoimentos reais (foto, nome, contexto), prints, números.
   Sem prova real: bloco `PREENCHER` e avise.
8. **Quem é o autor** — foto, 3 linhas de autoridade relevante ao tema.
9. **Oferta** — card de preço: o que inclui (checklist), preço "de/por" só se
   houve preço anterior real, parcelamento, botão, selos de pagamento seguro.
10. **Garantia** — selo + texto claro do prazo e de como pedir.
11. **FAQ** — 5–8 objeções reais: acesso, prazo, formato, suporte, pagamento,
    "serve para mim se…". Use `<details>`.
12. **CTA final** — repete a promessa em uma linha + botão.
13. **Rodapé** — nome/CNPJ, contato, termos e privacidade, aviso de
    resultados ("Resultados variam…") quando houver promessa de resultado.

Botão de compra: no hero, após "o que você recebe", na oferta e no CTA final.

## §2. Página de vendas curta (low ticket, até ~R$ 47)

Quem chega de anúncio já está aquecido; a página precisa confirmar e facilitar.

1. Hero com mockup, `h1`, 3 bullets de resultado, preço visível e botão.
2. "O que tem dentro" — 4–6 itens com ícone.
3. Prova curta (2–3 depoimentos ou prints) — ou `PREENCHER`.
4. Oferta + garantia no mesmo bloco, com o preço repetido.
5. FAQ com 4 perguntas.
6. Rodapé.

Meta: o botão aparece pelo menos 3 vezes; página inteira lida em até 60 s.

## §3. Página de captura (isca digital / lista)

1. `h1` com o que a pessoa ganha: "Baixe grátis a planilha de fluxo de caixa
   para MEI".
2. 3 bullets do que tem na isca.
3. Formulário com **no máximo** nome + e-mail (ou só WhatsApp). Botão: "Quero
   receber". Texto de privacidade embaixo ("Sem spam. Você pode sair quando
   quiser.").
4. Mockup da isca.
5. (Opcional) quem é o autor em 2 linhas.

Formulário: o site estático não guarda dados. Ofereça uma destas opções e
pergunte qual o usuário usa: Netlify Forms (`data-netlify="true"`, funciona ao
publicar na Netlify), formulário da ferramenta de e-mail dele (embed), ou
botão para WhatsApp com mensagem pronta. Inclua checkbox/consentimento LGPD.

## §4. Site institucional one-page (MEI, prestador, negócio local)

1. **Cabeçalho** — logo/nome, menu âncora (Serviços, Sobre, Depoimentos,
   Contato), botão WhatsApp. Menu vira botão hambúrguer no celular.
2. **Hero** — o que faz + onde + para quem: "Eletricista residencial em
   Campinas — atendimento no mesmo dia". Botão WhatsApp + telefone.
3. **Serviços** — 3–6 cards com nome, 1 frase de benefício, "a partir de R$"
   se o usuário quiser mostrar preço.
4. **Diferenciais** — 3–4 itens (prazo, garantia, nota no Google, anos de
   experiência) — só os verdadeiros.
5. **Sobre** — foto real + história curta.
6. **Trabalhos / galeria** — antes e depois, se houver.
7. **Depoimentos** — reais (pode citar avaliações do Google com nome).
8. **Área de atendimento + horário** — lista de bairros/cidades; mapa só se o
   usuário quiser (iframe do Google Maps pesa; prefira link "Ver no mapa").
9. **Contato** — WhatsApp, telefone, e-mail, Instagram, endereço.
10. **Rodapé** — nome, CNPJ do MEI, © ano.

SEO local: cidade no `title`, `h1` e meta description; marcação
`LocalBusiness` em JSON-LD (veja `publicacao.md`).

## §5. Link na bio

Página estreita (máx. 480 px), foto redonda, nome, 1 linha de quem é, 4–7
botões grandes empilhados (o principal em destaque, os outros em contorno),
ícones das redes no fim. Carrega instantâneo: zero imagem além da foto.

## §6. Página de obrigado

1. Confirmação clara: "Pronto! Seu acesso chegou no e-mail" + onde procurar
   (spam, promoções).
2. Próximo passo único: entrar no grupo, baixar o app, assistir à aula 1.
3. (Opcional) oferta de upsell com 1 botão — nunca algo que pareça cobrança
   automática.
4. Pixel: evento já é disparado pelo checkout da Kiwify; não duplique
   `Purchase` aqui.

## §7. Portfólio

Hero com nome + especialidade, grade de 6–9 trabalhos (imagem + título + 1
linha de resultado), seção "como trabalho" em 3 passos, depoimentos, contato.

---

## Fórmulas de título que funcionam

- [Resultado] em [prazo] sem [obstáculo]: "Saia das dívidas em 90 dias sem
  cortar tudo que você gosta"
- Para [público] que [situação]: "Para confeiteiras que querem vender bolo no
  pote todo dia"
- O [método] para [resultado]: "O método das 3 contas para separar o dinheiro
  do MEI"
- Pergunta de dor: "Seu MEI fatura, mas o dinheiro some?"

Escreva 3 opções, escolha a melhor e cite as outras duas no fim como ideia de
teste A/B.

## §8. Loja / marca de roupas (vitrine de moda)

Site estático não processa pagamento nem controla estoque. Escolha com o
usuário como a compra acontece e deixe isso claro na página:
- **Vitrine + WhatsApp** (mais comum para marca pequena): cada peça tem botão
  "Pedir no WhatsApp" com mensagem pronta (`Quero a peça X, tamanho __, cor __`).
- **Vitrine + checkout externo**: link de pagamento por peça (Mercado Pago,
  InfinitePay, Kiwify para produto físico, link da Shopify/Nuvemshop).
- **Loja completa** (carrinho, frete, estoque): recomende Nuvemshop/Shopify e
  use esta skill para a página de lançamento/coleção que leva até lá.

Seções:
1. **Hero editorial** — foto grande da coleção (modelo real, não banco de
   imagem), nome da coleção e 1 frase de estilo: "Coleção Verão 27 · linho
   que respira". Botão "Ver coleção".
2. **Categorias** — 3–4 blocos com foto (Vestidos, Camisas, Calças,
   Acessórios), em bento grid.
3. **Vitrine** — grade de produtos: foto 4:5, segunda foto no hover (desktop),
   nome, preço, "a partir de"/parcelamento, cores em bolinhas, botão de pedido.
   2 colunas no celular, 4 no desktop. Filtro simples por categoria com
   botões (`:has()` ou 10 linhas de JS), sem biblioteca.
4. **Guia de medidas** — tabela HTML (P, M, G, GG com busto/cintura/quadril
   em cm) e dica "Entre dois tamanhos? Fale com a gente". Reduz troca.
5. **Sobre a marca** — história, onde é feito, tecido/produção. Personalidade
   vende moda.
6. **Prova social** — fotos de clientes usando (com autorização), feed do
   Instagram como link (embed pesa).
7. **Políticas** — frete e prazo, troca e devolução (o CDC dá 7 dias de
   arrependimento em compra online), formas de pagamento.
8. **Rodapé** — Instagram, WhatsApp, CNPJ, políticas.

Design: fotos são 80% do resultado. Use as do usuário em WebP 4:5,
`loading="lazy"`, `width/height` definidos; fundo neutro (off-white, areia,
preto) e tipografia editorial (ex.: Fraunces ou Playfair + DM Sans). Deixe a
cor vir das roupas, não da interface. Sem fotos reais, use blocos marcados
`PREENCHER: foto` em vez de inventar produtos. JSON-LD `Product` por peça
(nome, imagem, preço, `availability`) ajuda a aparecer no Google Shopping
grátis.
