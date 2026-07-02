# Etapa 2 — Arquitetura

> Descreve arquitetura lógica, física, componentes, responsabilidades e os fluxos de dados, agentes, tools e chamadas LLM. Fonte: `README.md` + código atual (`src/`).

## 1. Arquitetura lógica

O sistema é um **pipeline de otimização e avaliação de prompts** sem servidor, composto por scripts CLI que orquestram três serviços externos (LangSmith Hub, LLM de resposta, LLM avaliador).

```text
┌──────────────────────────────────────────────────────────────┐
│                        CAMADA CLI (src/)                       │
│  pull_prompts.py   push_prompts.py   evaluate.py               │
└───────┬───────────────┬───────────────────┬───────────────────┘
        │               │                   │
        ▼               ▼                   ▼
┌──────────────────────────────────────────────────────────────┐
│                     CAMADA DE UTILIDADES                       │
│  utils.py (YAML IO, env, get_llm/get_eval_llm, validação)      │
│  metrics.py (LLM-as-Judge: F1, Clarity, Precision, ...)        │
└───────┬───────────────┬───────────────────┬───────────────────┘
        │               │                   │
        ▼               ▼                   ▼
┌──────────────┐ ┌───────────────┐ ┌──────────────────────────┐
│ LangChain Hub│ │  LangSmith     │ │  LLM Providers            │
│ (pull/push)  │ │  (datasets,    │ │  OpenAI / Google Gemini   │
│              │ │   tracing)     │ │  (resposta + avaliador)   │
└──────────────┘ └───────────────┘ └──────────────────────────┘
        ▲               ▲
        │               │
┌──────────────────────────────────────────────────────────────┐
│                     CAMADA DE DADOS (local)                    │
│  prompts/*.yml   datasets/bug_to_user_story.jsonl   .env       │
└──────────────────────────────────────────────────────────────┘
```

## 2. Arquitetura física

- **Ambiente**: máquina local (dev) com Python 3.9+ e `venv`.
- **Persistência local**: arquivos YAML (prompts) e JSONL (dataset).
- **Serviços remotos**:
  - **LangSmith API** (`https://api.smith.langchain.com`) — datasets, projetos, tracing.
  - **LangChain Hub** — armazenamento/versionamento público de prompts.
  - **OpenAI API** e/ou **Google Generative AI API** — inferência.
- **Configuração**: `.env` (não versionado) a partir de `.env.example`.
- **Execução**: sempre a partir da **raiz do repositório** (imports diretos `utils`/`metrics`).

## 3. Componentes e responsabilidades

| Componente | Arquivo | Responsabilidade | Estado |
| --- | --- | --- | --- |
| Pull CLI | `src/pull_prompts.py` | Baixar prompt v1 do Hub e salvar em YAML | Implementar |
| Push CLI | `src/push_prompts.py` | Validar e publicar prompt v2 (público) com metadados | Implementar |
| Evaluate CLI | `src/evaluate.py` | Orquestrar avaliação e reportar STATUS | Pronto |
| Métricas | `src/metrics.py` | LLM-as-Judge para F1/Clarity/Precision (+específicas) | Pronto |
| Utils | `src/utils.py` | IO YAML, env, factory de LLM, validação | Pronto |
| Testes | `tests/test_prompts.py` | Validar estrutura do prompt v2 | Implementar |
| Prompt v1 | `prompts/bug_to_user_story_v1.yml` | Baseline ruim | Incluso |
| Prompt v2 | `prompts/bug_to_user_story_v2.yml` | Prompt otimizado | Criar |
| Dataset | `datasets/bug_to_user_story.jsonl` | 15 exemplos (ground truth) | Incluso |

## 4. Fluxo dos dados

```text
.env ──► (config providers, chaves, username)
prompts/v1.yml ◄── hub.pull(leonanluppi/bug_to_user_story_v1)      [pull]
prompts/v2.yml ──► hub.push({username}/bug_to_user_story_v2)       [push]
datasets/*.jsonl ──► client.create_dataset + create_example       [evaluate]
Hub(v2) ──► hub.pull ──► ChatPromptTemplate                        [evaluate]
dataset.inputs ──► chain.invoke ──► answer                         [evaluate]
(answer, reference, question) ──► metrics ──► scores ──► STATUS    [evaluate]
```

Formato do exemplo do dataset:
```json
{"inputs": {"bug_report": "..."}, "outputs": {"reference": "..."}, "metadata": {"domain": "...", "type": "...", "complexity": "simple|medium|complex"}}
```

## 5. Fluxo dos "agentes" (LLM-as-Judge)

Não há agentes autônomos com tools. Os papéis de LLM são:

1. **LLM de resposta** (`LLM_MODEL`): recebe `bug_report` via `prompt | llm` e gera a User Story.
2. **LLM avaliador** (`EVAL_MODEL`): recebe (question, answer, reference) e devolve JSON `{score/precision/recall, reasoning}` para cada métrica.

```text
                 ┌────────────────────┐
  bug_report ──► │ Prompt v2 | LLM_MODEL │ ──► answer (User Story)
                 └────────────────────┘
 answer + reference + question
                 ┌───────────────────────────────────────────┐
             ──► │ EVAL_MODEL: F1  |  Clarity  |  Precision    │ ──► 3 scores
                 └───────────────────────────────────────────┘
 helpfulness = (clarity + precision) / 2
 correctness = (f1 + precision) / 2
```

## 6. Fluxo das Tools

O projeto não usa "tools" no sentido de function-calling. As "ferramentas" são os scripts CLI e as funções utilitárias:

- `save_yaml`/`load_yaml` — persistência de prompts.
- `check_env_vars` — guarda de configuração.
- `get_llm`/`get_eval_llm` — factory multi-provider.
- `validate_prompt_structure` — gate de qualidade do YAML.
- `format_score`/`print_section_header` — apresentação.
- `evaluate_f1_score`/`evaluate_clarity`/`evaluate_precision` — avaliadores (usados).
- `evaluate_tone_score`/`evaluate_acceptance_criteria_score`/`evaluate_user_story_format_score`/`evaluate_completeness_score` — avaliadores específicos (existentes, não usados pelo pipeline).

## 7. Fluxo completo das chamadas LLM (por execução de `evaluate.py`)

```text
Para cada 1 dos 15 exemplos:
  1x  chain.invoke        → LLM_MODEL   (gera answer)
  1x  evaluate_f1_score   → EVAL_MODEL  (precision/recall → F1)
  1x  evaluate_clarity    → EVAL_MODEL  (score clareza)
  1x  evaluate_precision  → EVAL_MODEL  (score precisão)
──────────────────────────────────────────────────────────────
Total ≈ 4 chamadas × 15 = ~60 chamadas LLM por avaliação completa
```

**Implicações**:
- Custo/latência proporcionais a 60 chamadas.
- No Gemini free (15 req/min) há risco de throttling → espaçar ou usar OpenAI.
- Métricas derivadas (helpfulness/correctness) **não** geram chamadas adicionais.

## 8. Decisões de arquitetura (resumo; ADRs completos podem evoluir no futuro)

- **AD-01**: Prompt Hub como fonte única para avaliação — garante que só o publicado é medido. Trade-off: obriga push antes de avaliar.
- **AD-02**: LLM-as-Judge com JSON estrito — flexível e sem ground-truth rígido; trade-off: não-determinismo.
- **AD-03**: Multi-provider por env var — portabilidade OpenAI/Gemini; trade-off: comportamento de métricas varia por modelo.
- **AD-04**: Métricas derivadas de 3 base — simplicidade; trade-off: correlação entre métricas (precision entra em 3 delas).
- **AD-05**: Scripts CLI executados da raiz — simplicidade didática; trade-off: dependência de CWD.

## 9. Pontos de extensão futuros

- Ativar as 4 métricas específicas de `metrics.py` no pipeline.
- Adicionar `evaluate` nativo do LangSmith com evaluators registrados.
- Empacotar `src/` como módulo instalável para remover dependência de CWD.
- Cache de respostas para reduzir custo em iterações.
