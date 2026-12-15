revisado_em: 2026-12-11
validade_dias: 90

# Tráfego Pago

> Plataformas de anúncio mudam interfaces, objetivos e políticas com frequência. Validade curta: revise via web quando vencido.

## Índice
1. Fundamentos e cálculo de viabilidade
2. Meta Ads (Facebook/Instagram)
3. Google Ads
4. TikTok Ads
5. LinkedIn Ads
6. Criativos
7. Testes e otimização
8. Rastreamento
9. Diagnóstico de problemas

## 1. Fundamentos
Antes de qualquer campanha:
- CPA máximo e ROAS de equilíbrio: `python scripts/calc_metricas.py equilibrio --ticket X --margem Y`.
- Projeção de verba: `python scripts/calc_metricas.py funil ...`.
- Verba de aprendizado: idealmente o suficiente para ~50 conversões/semana por conjunto otimizado; se não der, otimize para um evento mais acima no funil (lead, adição ao carrinho) ou concentre em menos conjuntos.
- Landing page e rastreamento prontos ANTES de gastar.

## 2. Meta Ads
- **Objetivos**: Reconhecimento, Tráfego, Engajamento, Cadastros (leads), Promoção do app, Vendas. Escolha pelo evento de negócio desejado.
- **Estrutura enxuta** (tendência atual: consolidação): poucas campanhas, públicos amplos, a variação está nos criativos. Advantage+ (campanhas de vendas automatizadas) costuma funcionar bem para e-commerce com pixel maduro.
- **Públicos**: amplo (deixa o algoritmo achar) · interesses (para contas novas/nichos) · semelhantes (lookalike de compradores) · personalizados (remarketing: visitantes, engajamento, lista de clientes).
- **Funil**: Frio (prospecção) → Morno (remarketing de engajamento/visitas 7–30 d) → Quente (carrinho/checkout 1–7 d) → Clientes (upsell, recompra).
- **Formulários instantâneos**: volume alto, qualidade menor; use pergunta qualificadora e integração rápida com WhatsApp/CRM.
- **Click-to-WhatsApp**: forte no Brasil para serviços e negócio local.
- **Biblioteca de Anúncios**: pesquise concorrentes antes de criar.
- Políticas sensíveis: saúde, finanças, emprego, moradia, política, antes/depois de corpo, atributos pessoais ("Você está acima do peso?") — reescreva sem apontar característica pessoal.

## 3. Google Ads
- **Rede de Pesquisa**: intenção alta. Estruture grupos por tema de intenção; anúncios responsivos com 10–15 títulos (até 30 caracteres) e 4 descrições (até 90). Palavras-chave de correspondência de frase/exata no início; palavras negativas desde o dia 1 ("grátis", "curso", "emprego", "o que é" — conforme o caso).
- **Performance Max**: usa todos os inventários; precisa de bons sinais (conversões, listas de clientes) e criativos variados. Separe marca de não-marca quando possível.
- **Shopping**: e-commerce; feed de produtos no Merchant Center bem otimizado (títulos com palavra-chave, GTIN, imagens).
- **YouTube/Demand Gen**: topo e meio de funil, remarketing visual.
- **Campanha de marca**: proteja seu nome se concorrentes compram ele.
- Métrica central: custo por conversão e valor de conversão; Índice de Qualidade (relevância do anúncio + página + CTR esperado) reduz custo.

## 4. TikTok Ads
Criativo nativo (parece conteúdo, não anúncio), Spark Ads com vídeos orgânicos e de criadores, renovação de criativos frequente (fadiga rápida). Bom para público jovem e produtos visuais/impulso.

## 5. LinkedIn Ads
B2B, ticket alto. Segmentação por cargo, empresa, setor, senioridade. CPC alto — compense com oferta de alto valor (diagnóstico, material específico) e Lead Gen Forms. Ótimo para ABM (lista de empresas-alvo).

## 6. Criativos
O criativo é a principal alavanca de performance. Produza por **ângulos** (não só variações de cor):
- Dor/problema · Resultado/desejo · Prova social/depoimento · Demonstração · Comparação/inimigo · Oferta/preço · Objeção quebrada · Curiosidade/novidade · Autoridade · UGC.
Para cada ângulo: 1 conceito, 3 ganchos, copy primária (curta e longa), headline, descrição, CTA, especificação visual.
Formatos comuns (confirme na plataforma): 9:16 (Stories/Reels/TikTok), 4:5 (feed), 1:1 (feed/universal), 1.91:1 (links/Google Display).

## 7. Testes e otimização
- Teste uma variável por vez quando o objetivo é aprender (criativo > público > página > oferta).
- Decida com dados suficientes: não pause no primeiro dia; defina antes "após X impressões/gasto, se CPA > Y, pause".
- Regra prática de escala: aumentos graduais de verba (~20–30% a cada poucos dias) em conjuntos estáveis, ou duplicar o vencedor.
- Fadiga: frequência subindo + CTR caindo + CPA subindo → novo criativo.
- Registre vencedores e perdedores em `memoria.py aprender --categoria resultado`.

## 8. Rastreamento
Pixel/tag + API de Conversões (Meta CAPI, conversões otimizadas do Google), UTMs padronizados (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content` = nome do criativo), GA4 com eventos-chave, eventos de compra com valor. Atenção à LGPD: banner de consentimento e política de privacidade.

## 9. Diagnóstico
| Sintoma | Causa provável | Ação |
|---|---|---|
| CPM alto | público pequeno, leilão concorrido, sazonalidade, baixa qualidade | ampliar público, novo criativo |
| CTR baixo (<~0,8% feed) | gancho/criativo fraco ou público errado | novos ângulos e ganchos |
| CTR bom, conversão baixa | página, oferta, velocidade, desalinhamento de mensagem | revisar LP e coerência anúncio→página |
| Leads baratos e ruins | formulário fácil demais, público amplo demais | pergunta qualificadora, otimizar para evento de qualidade |
| Resultado caiu de repente | fadiga, mudança de rastreamento, concorrência | checar frequência, eventos, Biblioteca de Anúncios |
Os valores de referência variam por nicho; compare principalmente com o histórico da própria conta.
