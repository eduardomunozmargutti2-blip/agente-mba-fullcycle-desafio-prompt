# Etapa 7 — Roadmap (fases técnicas para implementação com IA)

> Fases técnicas, bem direcionadas para execução por desenvolvedores **e agentes de IA (Windsurf)**. Seguem a ordem do README. Cada fase tem: Objetivo, Pré-requisitos, Entregáveis, Dependências, Critérios técnicos e Plano de implementação.
>
> Provider recomendado para robustez das métricas: **OpenAI** (`gpt-4o-mini` resposta / `gpt-4o` avaliação). Alternativa gratuita: **Gemini** (`gemini-2.5-flash`), atenção ao rate limit (ver RK-01).

---

## Fase 0 — Fundação (Setup)

- **Objetivo**: Ambiente executável e credenciais válidas.
- **Pré-requisitos**: Python 3.9+; contas LangSmith e provider de LLM.
- **Entregáveis**: `venv`, deps instaladas, `.env` preenchido.
- **Dependências**: nenhuma.
- **Critérios técnicos**:
  - `python -c "import langchain, langsmith, yaml, dotenv"` sem erro.
  - `check_env_vars` passa para o provider ativo.
- **Plano de implementação** (agente IA):
  1. Criar/ativar `venv` e `pip install -r requirements.txt`.
  2. Copiar `.env.example`→`.env`; preencher `LANGSMITH_API_KEY`, `USERNAME_LANGSMITH_HUB`, chave do provider.
  3. Definir `LLM_PROVIDER/LLM_MODEL/EVAL_MODEL`.
  - Referências: `PRPs/PRP-00-setup-configuracao.md`, `skills/estrutura-do-projeto.md`, `skills/seguranca.md`.

## Fase 1 — Pull (Requisito 1)

- **Objetivo**: `src/pull_prompts.py` baixa v1 do Hub e salva YAML.
- **Pré-requisitos**: Fase 0; acesso a `leonanluppi/bug_to_user_story_v1`.
- **Entregáveis**: `pull_prompts.py` implementado; `prompts/bug_to_user_story_v1.yml` gerado.
- **Dependências**: Fase 0.
- **Critérios técnicos**:
  - Script retorna 0; YAML com `system_prompt` não vazio.
  - Erros de credencial/404 tratados com mensagem acionável.
- **Plano de implementação** (agente IA):
  1. `check_env_vars(["LANGSMITH_API_KEY"])`.
  2. `hub.pull(...)` → extrair system/user → dict → `save_yaml`.
  3. `main()` com código de saída e logs padronizados.
  - Referências: `PRPs/PRP-01-pull-prompts.md`, `skills/langchain.md`, `skills/langsmith.md`, `skills/logging.md`.

## Fase 2 — Otimização do Prompt v2 (Requisito 2)

- **Objetivo**: `prompts/bug_to_user_story_v2.yml` otimizado (Few-shot + técnica adicional).
- **Pré-requisitos**: Fase 1 (baseline); Skills de técnicas.
- **Entregáveis**: YAML v2 válido com `techniques_applied` >= 2.
- **Dependências**: Fase 1.
- **Critérios técnicos**:
  - Passa `validate_prompt_structure` → `(True, [])`.
  - Contém persona, formato Markdown/User Story, Few-shot (>=2), edge cases; System vs User separados.
- **Plano de implementação** (agente IA):
  1. Aplicar **Role Prompting** (persona PM) + **regras explícitas** de formato.
  2. Inserir **Few-shot** (2–3 exemplos originais, sem contaminar dataset).
  3. Adicionar **CoT** (raciocínio interno) e **edge cases**.
  4. Preencher metadados e `techniques_applied`.
  - Referências: `PRPs/PRP-02-otimizacao-prompt-v2.md`, `skills/prompt-engineering/` (01,03,04,06,07,08).

## Fase 3 — Push (Requisito 3)

- **Objetivo**: `src/push_prompts.py` publica v2 público com metadados.
- **Pré-requisitos**: Fases 0 e 2.
- **Entregáveis**: `push_prompts.py` implementado; prompt `{username}/bug_to_user_story_v2` público.
- **Dependências**: Fase 2.
- **Critérios técnicos**:
  - Validação bloqueia prompt inválido.
  - Push retorna URL; prompt visível/público com tags/descrição/técnicas.
- **Plano de implementação** (agente IA):
  1. `check_env_vars(["LANGSMITH_API_KEY","USERNAME_LANGSMITH_HUB"])`.
  2. `load_yaml` v2 → `validate_prompt` → `ChatPromptTemplate.from_messages`.
  3. `hub.push(..., public)` + metadados; imprimir URL.
  - Referências: `PRPs/PRP-03-push-prompts.md`, `skills/langsmith.md`.

## Fase 4 — Iteração & Avaliação (Requisito 4)

- **Objetivo**: `evaluate.py` retorna APROVADO (5/5 >= 0.8).
- **Pré-requisitos**: Fase 3 (prompt publicado).
- **Entregáveis**: STATUS APROVADO; runs/tracing; scores por iteração.
- **Dependências**: Fase 3.
- **Critérios técnicos**:
  - Helpfulness, Correctness, F1, Clarity, Precision >= 0.8 e média >= 0.8.
  - Avaliação executa nos 15 exemplos sem exceção.
- **Plano de implementação** (agente IA):
  1. Rodar `python src/evaluate.py`; ler `reasoning` das métricas baixas.
  2. Ajustar v2 (Fase 2) → push (Fase 3) → reavaliar. Repetir 3–5×.
  3. Capturar evidências (tracing de >=3 exemplos).
  - Mitigações: RK-01 (rate limit) → OpenAI/backoff; RK-03 (variância) → reavaliar.
  - Referências: `PRPs/PRP-04-iteracao-avaliacao.md`, `skills/avaliacao.md`, `skills/observabilidade.md`.

## Fase 5 — Testes (Requisito 5)

- **Objetivo**: 6 testes pytest verdes sobre o v2.
- **Pré-requisitos**: Fase 2.
- **Entregáveis**: `tests/test_prompts.py` implementado.
- **Dependências**: Fase 2 (pode correr em paralelo à Fase 3/4).
- **Critérios técnicos**:
  - `pytest tests/test_prompts.py` → 6 passed.
  - Testes falham para v2 inválido.
- **Plano de implementação** (agente IA):
  1. Implementar os 6 testes com heurísticas robustas.
  2. Reusar `validate_prompt_structure` onde couber.
  - Referências: `PRPs/PRP-05-testes-validacao.md`, `skills/testes.md`.

## Fase 6 — Documentação & Entregável

- **Objetivo**: README com seções A/B/C e evidências.
- **Pré-requisitos**: Fases 2 e 4.
- **Entregáveis**: README atualizado; repositório público; link/screenshots.
- **Dependências**: Fases 2, 4.
- **Critérios técnicos**:
  - Seções "Técnicas Aplicadas (Fase 2)", "Resultados Finais", "Como Executar" presentes.
  - Tabela comparativa v1×v2; link público; >=3 traces.
- **Plano de implementação** (agente IA):
  1. Documentar técnicas + justificativa + exemplos do v2.
  2. Inserir tabela de métricas e evidências.
  3. Escrever guia de execução (raiz do repo).
  - Referências: `PRPs/PRP-06-documentacao-entregavel.md`.

---

## Linha do tempo / dependências

```text
Fase 0 ─► Fase 1 ─► Fase 2 ─► Fase 3 ─► Fase 4 ─► Fase 6
                         └────► Fase 5 (paralela)
```

## Definition of Done global
- Todos os requisitos do README implementados (RF-01..RF-12).
- `evaluate.py` APROVADO e `pytest` 6/6.
- README com evidências e documentação; prompt v2 público.
- Documentação (`docs/`, `PRPs/`, `skills/`, `tasks/`) consistente e rastreável.
