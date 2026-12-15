# Marketing Pro — Guia rápido

## Instalar
- **Claude.ai / app**: Configurações → Capacidades/Skills → "Enviar skill" → selecione `marketing-pro.zip`.
- **Claude Code**: descompacte em `~/.claude/skills/marketing-pro/` (todos os projetos) ou em `.claude/skills/marketing-pro/` do projeto.

## Primeiro uso
Diga algo como: "Vamos configurar o marketing da minha empresa". A skill faz 5 perguntas e monta o perfil da marca.

## Atalhos
/plano · /campanha · /conteudo 30 dias · /anuncio · /relatorio · /auditoria · /memoria · /atualizar

## Como ela se atualiza sozinha
1. **Memória da marca**: a cada tarefa registra preferências, correções, resultados de campanhas e fatos do negócio (`memoria/`).
2. **Playbooks com prazo de validade**: cada arquivo em `references/` tem data de revisão; quando vence e a tarefa depende dele, o Claude pesquisa na web e atualiza o conteúdo.
3. **Nova versão do pacote**: onde a skill é somente leitura (Claude.ai), o Claude gera `marketing-pro-vX.Y.Z.zip` com a memória embutida — reenvie esse arquivo para salvar a evolução.
4. **Revisão semanal (opcional)**: em ambientes com tarefas agendadas, peça "agende a revisão semanal do marketing".

## Ferramentas incluídas
- `scripts/calc_metricas.py` — CAC, LTV, ROAS, CPA de equilíbrio, projeção de funil, métricas de anúncio e e-mail.
- `scripts/gerar_calendario.py` — calendário editorial CSV com datas comerciais brasileiras (inclui Páscoa, Dia das Mães, Black Friday...).
- `scripts/memoria.py` — gerencia a memória viva.
- `scripts/checar_atualizacao.py` — diagnóstico de memória e validade dos playbooks.
- `scripts/empacotar.py` — gera nova versão do zip com a memória atualizada.
