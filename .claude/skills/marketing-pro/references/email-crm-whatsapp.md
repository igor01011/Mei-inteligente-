revisado_em: 2026-12-11
validade_dias: 180

# E-mail, CRM e WhatsApp

## Índice
1. E-mail marketing
2. Fluxos de automação essenciais
3. CRM e processo comercial
4. Pipedrive (quando conectado)
5. WhatsApp

## 1. E-mail marketing
- **Lista própria** é o ativo mais valioso: não depende de algoritmo.
- **Captura**: isca digital específica (checklist, diagnóstico, cupom, aula) > "assine nossa newsletter".
- **Entregabilidade**: domínio autenticado (SPF, DKIM, DMARC), limpar inativos periodicamente, evitar compra de lista (também viola LGPD), descadastro em 1 clique.
- **Assunto**: 30–50 caracteres, curiosidade ou benefício, pré-cabeçalho complementar. Gere 5 opções para teste A/B.
- **Corpo**: um objetivo por e-mail, um CTA, parágrafos curtos, escrito de pessoa para pessoa.
- Métricas: `python scripts/calc_metricas.py email ...`. Taxa de abertura é imprecisa (privacidade da Apple); priorize cliques e conversões.

## 2. Fluxos essenciais (em ordem de prioridade)
1. **Boas-vindas** (3–5 e-mails em ~7 dias): entrega da isca → história/por que existimos → melhor conteúdo → prova social → oferta inicial.
2. **Carrinho/checkout abandonado** (e-commerce): 1h, 24h, 72h (o último com incentivo, se a margem permitir).
3. **Pós-compra**: confirmação, como usar/onboarding, pedido de avaliação, cross-sell.
4. **Nutrição de leads** (B2B/ticket alto): conteúdo por estágio, gatilhos de lead scoring para o comercial.
5. **Reativação**: clientes sem compra há X dias (X = ciclo médio de recompra × 1,5).
6. **Aniversário/datas**.
Entregue cada fluxo como tabela: gatilho, atraso, assunto, objetivo, conteúdo resumido, CTA, condição de saída.

## 3. CRM e processo comercial
- **Funil de vendas** com etapas que representam ações do cliente (não da equipe): Lead → Qualificado → Reunião/diagnóstico → Proposta → Negociação → Ganho/Perdido.
- **Qualificação**: BANT (orçamento, autoridade, necessidade, tempo) ou GPCT. Defina critérios MQL (marketing) e SQL (vendas) por escrito — o acordo entre marketing e vendas (SLA) evita a briga "lead ruim × vendedor lento".
- **Lead scoring**: perfil (fit) + comportamento (engajamento). Ex.: cargo decisor +20, visitou preços +15, abriu 3 e-mails +5.
- **Cadência**: 6–8 toques em 2–3 semanas, multicanal (e-mail, WhatsApp, ligação, LinkedIn).
- **Motivos de perda** padronizados → retroalimentam marketing (registre na memória).
- **Tempo de resposta**: responder leads em minutos aumenta muito a conversão; automatize o primeiro contato.

## 4. Pipedrive (quando o conector estiver disponível)
Use as ferramentas do Pipedrive para:
- Ler funis, etapas e campos (`getAccountContext` primeiro) e analisar taxa de conversão por etapa, tempo médio em cada etapa e motivos de perda.
- Encontrar negócios parados (sem atividade há X dias) e sugerir/agendar follow-ups.
- Cruzar origem do lead com taxa de ganho para dizer quais canais de marketing trazem clientes de verdade — insight valioso para registrar em `aprendizados.md` como `resultado`.
Antes de criar ou alterar negócios, pessoas, atividades, notas ou enviar e-mails pelo CRM, confirme com o usuário — são ações visíveis para a equipe e para clientes.

## 5. WhatsApp
- Canal de maior conversão no Brasil para muitos segmentos, mas invasivo se mal usado.
- **WhatsApp Business**: catálogo, mensagens automáticas de saudação/ausência, respostas rápidas, etiquetas por etapa do funil.
- **API oficial (via provedores)**: disparos com modelos aprovados, chatbot, integração com CRM. Mensagens ativas só para quem deu consentimento (opt-in) — LGPD e políticas da Meta; listas compradas geram bloqueio do número.
- **Scripts**: abertura personalizada → pergunta de diagnóstico → resposta curta → áudio curto quando gerar proximidade → proposta clara → follow-up em 24h/72h.
- Grupos/Comunidades e Canais: lançamentos, ofertas, comunidade de clientes.
- Entregue scripts como sequência de mensagens com variações para cada objeção comum.
