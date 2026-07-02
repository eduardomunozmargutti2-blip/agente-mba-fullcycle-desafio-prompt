# Etapa 1 — Levantamento de Requisitos

> Baseado integralmente no `README.md` (Source of Truth). A ordem das etapas segue a ordem do README.

## 1. Objetivo principal

Entregar software Python que faz **pull → otimização → push → avaliação** de prompts no LangSmith, atingindo **>= 0.8 em TODAS as 5 métricas** para o caso "Bug → User Story".

## 2. Objetivos secundários

- Documentar o processo de otimização no `README.md`.
- Tornar o prompt v2 **público** no LangSmith Hub.
- Prover **evidências** (dashboard/tracing) e **testes** de validação do prompt.
- Suportar **multi-provider** (OpenAI e Gemini) sem alterar o pipeline.

## 3. Ordem oficial das etapas (README)

1. **Pull** do prompt inicial (`leonanluppi/bug_to_user_story_v1`).
2. **Otimização** → criar `prompts/bug_to_user_story_v2.yml`.
3. **Push e Avaliação** (push público + rodar `evaluate.py`).
4. **Iteração** (3–5 ciclos até todas métricas >= 0.8).
5. **Testes de Validação** (6 testes em `tests/test_prompts.py`).

## 4. Requisitos funcionais (RF)

| ID | Requisito | Origem README |
| --- | --- | --- |
| RF-01 | Conectar ao LangSmith com credenciais do `.env` | Req. 1 |
| RF-02 | Pull de `leonanluppi/bug_to_user_story_v1` | Req. 1 |
| RF-03 | Salvar prompt em `prompts/bug_to_user_story_v1.yml` | Req. 1 |
| RF-04 | Criar `prompts/bug_to_user_story_v2.yml` otimizado | Req. 2 |
| RF-05 | Aplicar Few-shot (obrigatório) + >=1 técnica adicional | Req. 2 |
| RF-06 | Prompt v2 com instruções claras, regras, edge cases, System vs User | Req. 2 |
| RF-07 | Push público de `{username}/bug_to_user_story_v2` com metadados | Req. 3 |
| RF-08 | Validar prompt antes do push | Req. 3 (push_prompts) |
| RF-09 | Executar avaliação com 5 métricas | Req. 3/4 |
| RF-10 | Iterar até todas métricas >= 0.8 | Req. 4 |
| RF-11 | Implementar 6 testes pytest de validação do prompt | Req. 5 |
| RF-12 | Documentar técnicas, resultados e execução no README | Entregável |

## 5. Requisitos não funcionais (RNF)

| ID | Requisito | Detalhe |
| --- | --- | --- |
| RNF-01 | Linguagem | Python 3.9+ |
| RNF-02 | Framework | LangChain (`langchain.hub`) |
| RNF-03 | Plataforma de avaliação | LangSmith + Prompt Hub |
| RNF-04 | Formato de prompts | YAML |
| RNF-05 | Multi-provider | OpenAI (`gpt-4o-mini`/`gpt-4o`) e Gemini (`gemini-2.5-flash`) |
| RNF-06 | Custo | ~$1–5 (OpenAI) / free tier (Gemini, 15 req/min) |
| RNF-07 | Reprodutibilidade | `temperature=0`, dependências fixadas |
| RNF-08 | Observabilidade | Tracing do LangSmith habilitado |
| RNF-09 | Não alterar arquivos prontos | `evaluate.py`, `metrics.py`, `utils.py`, dataset |

## 6. Casos de uso

- **UC-01**: Desenvolvedor faz pull do prompt ruim para inspeção local.
- **UC-02**: Desenvolvedor edita o prompt v2 aplicando técnicas.
- **UC-03**: Desenvolvedor publica o prompt v2 público no Hub.
- **UC-04**: Sistema avalia o prompt v2 contra 15 exemplos e reporta aprovação.
- **UC-05**: Desenvolvedor itera em prompt com base em métricas baixas.
- **UC-06**: CI/desenvolvedor roda `pytest` para validar estrutura do prompt.

## 7. Regras de negócio

- **RN-01**: Aprovação exige **todas** as 5 métricas >= 0.8 **e** média >= 0.8.
- **RN-02**: Few-shot é **obrigatório** na v2.
- **RN-03**: Mínimo de **2 técnicas** declaradas em `techniques_applied`.
- **RN-04**: Prompt v2 deve ser **público** no Hub.
- **RN-05**: Datasets de avaliação **não podem** ser alterados.
- **RN-06**: `system_prompt` não pode conter `TODO`/`[TODO]` nem estar vazio.

## 8. Fluxos

- **Fluxo principal**: `pull_prompts.py` → editar `v2.yml` → `push_prompts.py` → `evaluate.py` → (se reprovado) iterar.
- **Fluxo de avaliação**: dataset `.jsonl` → LangSmith dataset → `hub.pull(v2)` → `prompt|llm` por exemplo → F1/Clarity/Precision → deriva Helpfulness/Correctness → STATUS.

## 9. Integrações

- **LangSmith Client** (datasets, tracing, projeto).
- **LangChain Hub** (`hub.pull`, `hub.push`).
- **OpenAI API** e **Google Gemini API** (LLMs de resposta e de avaliação).

## 10. Agentes, Ferramentas, Bibliotecas, Dependências

- **Agentes**: não há agentes autônomos; há **LLM-as-Judge** (avaliadores) e a chain de resposta.
- **Ferramentas/scripts**: `pull_prompts.py`, `push_prompts.py`, `evaluate.py`, `metrics.py`, `utils.py`.
- **Bibliotecas**: langchain 0.3.13, langchain-core 0.3.28, langchain-community 0.3.13, langsmith 0.2.7, langchain-openai 0.2.14, langchain-google-genai 2.0.8, python-dotenv 1.0.1, pyyaml 6.0.2, pydantic 2.10.4, pytest 8.3.4.

## 11. Restrições

- Não alterar `evaluate.py`, `metrics.py`, `utils.py`, dataset.
- Executar scripts a partir da **raiz** do repositório.
- Necessária conta/credenciais do LangSmith e do provider de LLM.

## 12. Riscos (com mitigação → ver PRPs/roadmap)

| ID | Risco | Mitigação |
| --- | --- | --- |
| RK-01 | Rate limit Gemini free | Usar OpenAI ou espaçar execução |
| RK-02 | JSON inválido do juiz | `extract_json_from_response` + prompt estrito |
| RK-03 | Não-determinismo do juiz | `temperature=0`, múltiplas execuções |
| RK-04 | Push com nome/username errado | Validar `USERNAME_LANGSMITH_HUB` antes |
| RK-05 | CWD incorreto quebra imports | Documentar execução a partir da raiz |
| RK-06 | Métricas < 0.8 | Iterar técnicas (Few-shot + CoT/Role) |
| RK-07 | Custo OpenAI | Usar `gpt-4o-mini` na resposta |

## 13. Critérios de aceite globais

- `pull_prompts.py` gera `prompts/bug_to_user_story_v1.yml` a partir do Hub.
- `prompts/bug_to_user_story_v2.yml` válido (passa `validate_prompt_structure`).
- `push_prompts.py` publica prompt público e verificável no dashboard.
- `evaluate.py` retorna **APROVADO** (5/5 métricas >= 0.8).
- `pytest tests/test_prompts.py` com os 6 testes passando.
- README com as 3 seções obrigatórias.

## 14. Dúvidas / pontos em aberto

- **Q1**: O handle de pull é fixo (`leonanluppi/...`) — confirmar acesso público. (Assumido público.)
- **Q2**: As 4 métricas específicas de `metrics.py` entram na nota? **Não** — `evaluate.py` usa só F1/Clarity/Precision (+derivadas). Registrado como D1/D2 na Etapa 0.
- **Q3**: Qual provider padrão para entrega? `.env.example` sugere `google/gemini-2.5-flash`; README sugere OpenAI para robustez. Decisão no roadmap.

---

## 15. Matriz de Rastreabilidade (Requisito × Arquivos × Status)

| Requisito | Arquivos envolvidos | Status | Observações |
| --- | --- | --- | --- |
| RF-01 Conectar LangSmith | `src/pull_prompts.py`, `.env` | Não iniciado | `Client()`/`hub` usam `LANGSMITH_API_KEY` |
| RF-02 Pull v1 | `src/pull_prompts.py` | Não iniciado | `hub.pull("leonanluppi/bug_to_user_story_v1")` |
| RF-03 Salvar v1 | `src/pull_prompts.py`, `src/utils.py` (`save_yaml`), `prompts/bug_to_user_story_v1.yml` | Parcial | Arquivo já existe (D3); script deve gerá-lo |
| RF-04 Criar v2 | `prompts/bug_to_user_story_v2.yml` | Não iniciado | Criar do zero |
| RF-05 Técnicas | `prompts/bug_to_user_story_v2.yml` | Não iniciado | Few-shot + CoT/Role/ToT/SoT/ReAct |
| RF-06 Qualidade v2 | `prompts/bug_to_user_story_v2.yml` | Não iniciado | System/User, regras, edge cases |
| RF-07 Push público | `src/push_prompts.py` | Não iniciado | `hub.push` + metadados + público |
| RF-08 Validar prompt | `src/push_prompts.py`, `src/utils.py` (`validate_prompt_structure`) | Parcial | Helper pronto; `validate_prompt` local a implementar |
| RF-09 Avaliação | `src/evaluate.py`, `src/metrics.py` | Implementado | Pronto; não alterar |
| RF-10 Iteração | `prompts/bug_to_user_story_v2.yml`, `src/evaluate.py` | Não iniciado | Loop push→evaluate |
| RF-11 Testes | `tests/test_prompts.py`, `src/utils.py` | Não iniciado | 6 testes pytest |
| RF-12 Documentação | `README.md`, `docs/` | Parcial | README base pronto; seções a adicionar |
| RNF-05 Multi-provider | `src/utils.py`, `.env` | Implementado | `get_llm`/`get_eval_llm` |
| RNF-08 Observabilidade | `.env` (`LANGSMITH_TRACING`), `src/evaluate.py` | Implementado | Tracing automático |
