# Planejamento e escala

## 1. Antes de gastar 1 real (checklist)

Confira e cite no plano o que estiver faltando:

- **Oferta**: preço, 1–3 order bumps complementares (R$ 7–27 cada, entrega imediata,
  ex.: versão em áudio, planilha, bônus avançado), upsell one-click (R$ 37–97) e
  downsell. Sem bump, recomende criar antes de escalar.
- **Página**: página de vendas curta ou checkout direto. Para ticket ≤ R$ 27, página
  curta (dobra com promessa + prova + preço) costuma converter 3–8% do clique;
  checkout direto funciona quando o criativo já vendeu.
- **Pixel + API de conversões** configurados na Kiwify com evento Purchase com valor.
  Teste uma compra antes de subir. Use UTMs (`utm_source=meta&utm_campaign={{campaign.name}}&utm_content={{ad.name}}`)
  para cruzar com as vendas reais.
- **Conta**: Business Manager verificado, forma de pagamento, página e Instagram
  ligados, domínio verificado.
- **Criativos**: mínimo 3–5 por teste, de ângulos diferentes (ver `criativos.md`).

## 2. Orçamento

Base: **CPA alvo** (do script). Cada conjunto de teste precisa de dinheiro para
gerar algumas compras em 3–4 dias.

| Orçamento diário total | Estrutura sugerida |
|---|---|
| até R$ 50 | 1 campanha ABO, 1–2 conjuntos abertos, 3–4 criativos |
| R$ 50–150 | 1 campanha de teste ABO (2–4 conjuntos, R$ 20–40 cada) |
| R$ 150–500 | teste ABO (30–40% da verba) + campanha de escala CBO/Advantage+ com vencedores (60–70%) |
| acima de R$ 500 | Advantage+ Sales/CBO de escala + testes contínuos de criativo + remarketing pequeno |

Regra prática: orçamento por conjunto ≥ 1× CPA alvo por dia; ideal 1,5–2×.

## 3. Estrutura de teste padrão

- **Objetivo**: Vendas, otimizando para **Compra** (Purchase). Se a conta é nova e
  não gera nenhuma compra em 3–4 dias com orçamento adequado, um passo intermediário é
  otimizar para Iniciar Finalização de Compra, voltando a Compra quando houver volume.
- **Campanha de teste (ABO)**: orçamento no conjunto, para controlar o gasto por teste.
- **Conjuntos**: público aberto (Brasil, idade e gênero coerentes com o produto, sem
  interesses) ou Advantage+ audience. Teste interesse só se o nicho for muito
  específico. Posicionamentos Advantage+ (automáticos).
- **Anúncios**: 3–5 criativos por conjunto, cada um um ângulo. Ou: 1 conjunto por
  ângulo, com variações de gancho dentro.
- **Nomenclatura**: `[TESTE] Produto | Objetivo | Data`, `CJ01 Aberto 25-55 F`, `AD01 UGC Dor-Tempo v1`.
- **Janela**: avalie depois de 3 dias ou depois de gastar 2× CPA alvo por conjunto.

## 4. Regras de corte e decisão (por anúncio/conjunto)

| Situação | Ação |
|---|---|
| Gastou 1× CPA alvo, CTR (link) < 0,7% e sem IC | Pausar anúncio (criativo não para o dedo) |
| Gastou 1,5–2× CPA alvo sem compra | Pausar |
| Compras com CPA ≤ CPA alvo por 2–3 dias | Vencedor: escalar |
| CPA entre alvo e equilíbrio | Manter, testar novos criativos/bumps |
| CPA > equilíbrio por 3 dias com volume | Pausar ou mexer na oferta/página |

## 5. Escala

- **Vertical**: +20–30% do orçamento a cada 24–48 h enquanto o CPA estiver ≤ alvo.
  Se o CPA subir mais de 30% acima do alvo por 2 dias, volte um degrau.
- **Horizontal**: duplicar o conjunto vencedor (novo público/novo posicionamento) ou
  levar os anúncios vencedores (por ID de post, para manter prova social) para a
  campanha de escala CBO/Advantage+.
- **Criativo**: a escala morre por fadiga. Frequência > 2,5–3 em 7 dias com CTR caindo
  = hora de novos criativos. Planeje 3–5 criativos novos por semana em escala.
- **Remarketing**: só com volume (dezenas de milhares de visitas/mês); para low ticket
  pequeno, normalmente não vale separar.

## 6. Modelo de plano (use esta estrutura)

1. Resumo (verba, estrutura, meta de CPA, quando reavaliar)
2. Economia unitária (saída do script)
3. Checklist pré-lançamento (o que falta)
4. Estrutura: tabela campanha → conjuntos → anúncios, com orçamento
5. Regras de corte e escala com os números deste produto
6. Cronograma dos primeiros 7–14 dias
7. Suposições
