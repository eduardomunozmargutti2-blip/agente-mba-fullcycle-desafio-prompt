# Etapa 0 — Análise Inicial

> **Fonte da verdade:** `README.md`. Em caso de divergência entre código e README, o README prevalece e a divergência é registrada aqui.

## 1. Objetivo do projeto (resumo)

Entregar um software em Python capaz de:

1. Fazer **pull** de um prompt de baixa qualidade do LangSmith Prompt Hub.
2. **Refatorar/otimizar** esse prompt com técnicas avançadas de Prompt Engineering.
3. Fazer **push** do prompt otimizado (v2) de volta ao LangSmith, público e versionado.
4. **Avaliar** a qualidade com 5 métricas (Helpfulness, Correctness, F1-Score, Clarity, Precision).
5. **Atingir >= 0.8 em TODAS as 5 métricas** (não apenas na média).

Domínio funcional: converter **relatos de bug** em **User Stories** ágeis com critérios de aceitação.

## 2. Estrutura completa do repositório (estado atual)

```text
agente-mba-fullcycle-desafio-prompt/
├── .env.example              # Template de variáveis de ambiente
├── .gitignore
├── requirements.txt          # Dependências Python fixadas
├── README.md                 # SOURCE OF TRUTH
├── prompts/
│   └── bug_to_user_story_v1.yml   # Prompt inicial RUIM (já incluso)
├── datasets/
│   └── bug_to_user_story.jsonl    # 15 exemplos (já incluso)
├── src/
│   ├── __init__.py
│   ├── pull_prompts.py       # ESQUELETO (implementar)
│   ├── push_prompts.py       # ESQUELETO (implementar)
│   ├── evaluate.py           # PRONTO (não alterar)
│   ├── metrics.py            # PRONTO (não alterar)
│   └── utils.py              # PRONTO (não alterar)
└── tests/
    ├── __init__.py
    └── test_prompts.py       # ESQUELETO (implementar 6 testes)
```

## 3. Inventário de arquivos e estado de implementação

| Arquivo | Papel | Estado | Evidência |
| --- | --- | --- | --- |
| `README.md` | Especificação oficial | Completo | 337 linhas, requisitos 1–5 |
| `requirements.txt` | Dependências | Pronto | langchain 0.3.13, langsmith 0.2.7, langchain-openai 0.2.14, langchain-google-genai 2.0.8, pyyaml, pytest |
| `.env.example` | Config | Pronto | `LANGSMITH_*`, `USERNAME_LANGSMITH_HUB`, `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `LLM_PROVIDER/MODEL/EVAL_MODEL` |
| `prompts/bug_to_user_story_v1.yml` | Prompt base ruim | Pronto (incluso) | `system_prompt` vago, sem persona/exemplos, `{bug_report}` duplicado |
| `datasets/bug_to_user_story.jsonl` | Dataset de avaliação | Pronto | 15 linhas JSONL `{inputs, outputs, metadata}` |
| `src/utils.py` | Helpers | Pronto | `load_yaml`, `save_yaml`, `check_env_vars`, `format_score`, `print_section_header`, `validate_prompt_structure`, `get_llm`, `get_eval_llm` |
| `src/metrics.py` | Avaliadores LLM-as-Judge | Pronto | 7 funções (3 gerais + 4 específicas) |
| `src/evaluate.py` | Pipeline de avaliação | Pronto | pull → dataset → invoke → métricas → status |
| `src/pull_prompts.py` | Pull do Hub | **Não iniciado** | Corpo das funções = `...` |
| `src/push_prompts.py` | Push ao Hub | **Não iniciado** | Corpo das funções = `...` |
| `tests/test_prompts.py` | Testes de validação | **Não iniciado** | 6 métodos com `pass` |
| `prompts/bug_to_user_story_v2.yml` | Prompt otimizado | **Não existe** | Deve ser criado do zero |

## 4. O que já está implementado

- **Avaliação completa** (`evaluate.py`): carrega o `.jsonl`, cria/atualiza dataset no LangSmith, puxa o prompt v2 do Hub, roda a chain `prompt | llm`, calcula métricas e imprime STATUS APROVADO/REPROVADO.
- **Métricas** (`metrics.py`): implementação LLM-as-Judge de F1, Clarity e Precision (usadas) e Tone, Acceptance Criteria, User Story Format, Completeness (não usadas pelo pipeline atual).
- **Utilitários** (`utils.py`): abstração multi-provider (`get_llm`/`get_eval_llm`) para OpenAI e Google Gemini, IO de YAML, validação estrutural de prompt.
- **Insumos**: prompt v1 ruim e dataset de 15 bugs.

## 5. O que falta implementar

1. `src/pull_prompts.py` — conectar ao LangSmith, `hub.pull("leonanluppi/bug_to_user_story_v1")`, serializar e salvar em `prompts/bug_to_user_story_v1.yml`.
2. `prompts/bug_to_user_story_v2.yml` — prompt otimizado (Few-shot obrigatório + >=1 técnica adicional; >=2 técnicas nos metadados).
3. `src/push_prompts.py` — ler v2, validar, `hub.push("{username}/bug_to_user_story_v2", ...)` público, com metadados.
4. `tests/test_prompts.py` — implementar os 6 testes exigidos.
5. `README.md` — seções "Técnicas Aplicadas (Fase 2)", "Resultados Finais", "Como Executar".

## 6. Como o código atual atende ao README

- Requisito 4 (iteração/avaliação) e as métricas: **totalmente atendidos** por `evaluate.py` + `metrics.py`.
- Requisitos 1, 3, 5: **esqueletos** presentes, corpo a implementar.
- Requisito 2: **pendente** (arquivo v2 inexistente).

## 7. Padrões arquiteturais e convenções observados

- **Camada de scripts** em `src/` executados como `python src/<script>.py` (imports diretos de `utils`, `metrics` — dependem do CWD na raiz).
- **Config via `.env`** + `python-dotenv` (`load_dotenv()` no topo de cada módulo).
- **Multi-provider** por variável `LLM_PROVIDER` (`openai`/`google`), com modelo principal (`LLM_MODEL`) e de avaliação (`EVAL_MODEL`) separados.
- **LLM-as-Judge**: cada métrica pede JSON estrito ao avaliador e extrai via `extract_json_from_response`.
- **Prompt Hub como fonte única**: `evaluate.py` só avalia o que está publicado (obriga push antes de avaliar).
- **Prompts em YAML** com campos `description`, `system_prompt`, `user_prompt`, `version`, `tags` e (na v2) `techniques_applied`.
- **Saída de terminal padronizada** (`print_section_header`, `format_score` com ✓/✗).
- Idioma do domínio: **português** (prompts, mensagens, dataset).

## 8. Divergências código × README (README prevalece)

| # | Divergência | README | Código | Decisão |
| --- | --- | --- | --- | --- |
| D1 | Nº de métricas | "5 métricas implementadas" | `metrics.py` tem 7 funções (3 gerais + 4 específicas) | As 5 oficiais são `helpfulness, correctness, f1_score, clarity, precision`; as 4 específicas existem mas **não são usadas** por `evaluate.py`. Manter como estão (não alterar arquivos prontos). |
| D2 | Métricas "base" vs "derivadas" | README lista 5 métricas planas | `evaluate.py` calcula 3 base (F1, Clarity, Precision) e **deriva** `helpfulness=(clarity+precision)/2` e `correctness=(f1+precision)/2` | Documentar a fórmula na arquitetura; não alterar código. |
| D3 | Prompt v1 | "Faz pull e salva em `prompts/bug_to_user_story_v1.yml`" | Arquivo v1 **já existe** localmente | `pull_prompts.py` deve sobrescrever/gerar o arquivo a partir do Hub; o v1 local serve de referência do "ruim". |
| D4 | Nome do prompt no pull | `leonanluppi/bug_to_user_story_v1` | Não referenciado (esqueleto) | Usar o handle do README. |
| D5 | Variáveis de ambiente | README cita `.env` genérico | `.env.example` usa `LANGSMITH_*` + `USERNAME_LANGSMITH_HUB` | Seguir `.env.example` (compatível com `evaluate.py`). |
| D6 | Execução | README: `python src/push_prompts.py` etc. | Scripts importam `utils`/`metrics` sem pacote | Executar **a partir da raiz** do repositório. |

## 9. Riscos técnicos iniciais

- **Rate limit do Gemini free** (15 req/min): a avaliação faz 3 chamadas de juiz × 15 exemplos = 45 chamadas → risco de throttling. Mitigação: OpenAI ou backoff/execução espaçada.
- **Parsing de JSON do juiz**: modelos podem devolver texto fora do JSON. Mitigado por `extract_json_from_response`, mas ainda frágil.
- **Não-determinismo do LLM-as-Judge**: scores podem variar entre execuções mesmo com `temperature=0`.
- **CWD dependente**: rodar fora da raiz quebra imports.
- **Prompt Hub público**: exige push bem-sucedido antes de avaliar; nomes/username corretos.
- **Custo OpenAI**: ~$1–5 conforme README.

## 10. Conclusão da Etapa 0

O projeto está com toda a **infraestrutura de avaliação pronta** e depende da implementação de **pull, prompt v2, push e testes** — exatamente na ordem do README. As próximas etapas seguem essa sequência sem alterá-la.
