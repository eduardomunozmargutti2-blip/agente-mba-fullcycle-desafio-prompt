---
trigger: always_on
---

# Contexto do Projeto — Pull, Otimização e Avaliação de Prompts (LangChain + LangSmith)

## Fonte da verdade
- `README.md` (raiz) é a **Source of Truth**. Em qualquer divergência entre código e README, o **README prevalece**.
- Divergências conhecidas estão em `docs/00-analise-inicial.md` (seção 8).

## Onde buscar contexto antes de agir
- **Requisitos e rastreabilidade:** `docs/01-requisitos-matriz.md` e `docs/README.md`.
- **Arquitetura e fluxos:** `docs/02-arquitetura.md`.
- **Decomposição em módulos:** `docs/03-decomposicao-modulos.md`.
- **Planos de execução (na ordem do README):** `PRPs/` (PRP-00 a PRP-06) — sempre siga esta ordem.
- **Roadmap e fases:** `docs/07-roadmap.md`.
- **Backlog acionável:** `tasks/backlog.md`.
- **Boas práticas reutilizáveis:** `skills/` (gerais) e `skills/prompt-engineering/` (técnicas).

## Regras de implementação
- Siga **exatamente a ordem dos requisitos do README** (Pull → Otimização → Push → Iteração/Avaliação → Testes).
- Ao **otimizar prompts** (`prompts/bug_to_user_story_v2.yml`), consulte `skills/prompt-engineering/`: Few-shot é **obrigatório** + ao menos uma técnica adicional (CoT, ToT, SoT, ReAct ou Role Prompting). Declare `techniques_applied` (>= 2).
- **NÃO altere** `src/evaluate.py`, `src/metrics.py`, `src/utils.py` nem `datasets/bug_to_user_story.jsonl` (arquivos prontos).
- Implemente apenas: `src/pull_prompts.py`, `src/push_prompts.py`, `prompts/bug_to_user_story_v2.yml`, `tests/test_prompts.py` e as seções do `README.md`.
- **Execute scripts a partir da raiz** do repositório (`python src/<script>.py`) — os imports `utils`/`metrics` dependem do CWD.
- Segredos apenas no `.env` (nunca commitar/logar chaves).

## Critério de aprovação
- Todas as 5 métricas (Helpfulness, Correctness, F1-Score, Clarity, Precision) **>= 0.8** e média **>= 0.8**.
- `pytest tests/test_prompts.py` com os 6 testes passando.
