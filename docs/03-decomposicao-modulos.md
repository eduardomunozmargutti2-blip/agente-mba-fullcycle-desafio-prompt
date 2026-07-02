# Etapa 3 — Decomposição em Módulos

> Módulos independentes derivados dos requisitos, **na ordem do README**. Cada módulo vira um PRP (Etapa 4).
>
> Escala de complexidade: Baixa / Média / Alta. Estimativa em pontos ideais (1 ponto ≈ meio período de trabalho).

## Visão geral

| Módulo | Nome | Req. README | Complexidade | Estimativa | PRP |
| --- | --- | --- | --- | --- | --- |
| M0 | Setup & Configuração | Pré-requisito | Baixa | 1 | PRP-00 |
| M1 | Pull do prompt v1 | Req. 1 | Média | 2 | PRP-01 |
| M2 | Otimização do prompt v2 | Req. 2 | Alta | 5 | PRP-02 |
| M3 | Push do prompt v2 | Req. 3 | Média | 2 | PRP-03 |
| M4 | Iteração & Avaliação | Req. 4 | Alta | 4 | PRP-04 |
| M5 | Testes de validação | Req. 5 | Baixa | 2 | PRP-05 |
| M6 | Documentação & Entregável | Entregável | Média | 2 | PRP-06 |

---

## M0 — Setup & Configuração

- **Objetivo**: Ambiente Python + credenciais prontos para executar todos os scripts.
- **Escopo**: `venv`, `pip install -r requirements.txt`, `.env` a partir de `.env.example`, escolha de provider.
- **Entradas**: `requirements.txt`, `.env.example`, chaves de API.
- **Saídas**: `.env` preenchido, dependências instaladas, `USERNAME_LANGSMITH_HUB` definido.
- **Dependências**: nenhuma.
- **Critérios de aceite**: `python -c "import langchain, langsmith"` OK; `check_env_vars` passa para o provider escolhido.
- **Complexidade**: Baixa. **Estimativa**: 1. 
- **Riscos**: chaves inválidas; provider incorreto → mitigado por `check_env_vars`.

## M1 — Pull do prompt v1

- **Objetivo**: Baixar `leonanluppi/bug_to_user_story_v1` e salvar em `prompts/bug_to_user_story_v1.yml`.
- **Escopo**: implementar `pull_prompts_from_langsmith()` e `main()` em `src/pull_prompts.py`.
- **Entradas**: `LANGSMITH_API_KEY`, handle do prompt.
- **Saídas**: arquivo YAML local do v1 (serialização do template).
- **Dependências**: M0.
- **Critérios de aceite**: arquivo gerado com `system_prompt`/estrutura; script retorna 0; mensagens de erro claras se não encontrado.
- **Complexidade**: Média. **Estimativa**: 2.
- **Riscos**: divergência D3 (arquivo já existe); handle inacessível → tratar erro.

## M2 — Otimização do prompt v2

- **Objetivo**: Criar `prompts/bug_to_user_story_v2.yml` otimizado que atinja >=0.8 em todas as métricas.
- **Escopo**: `system_prompt` com persona, regras, formato User Story, Few-shot (2–3 exemplos), edge cases; `user_prompt`; metadados com `techniques_applied` (>=2).
- **Entradas**: v1 (baseline), dataset (padrão de referência), Skills de técnicas.
- **Saídas**: YAML v2 válido (passa `validate_prompt_structure`).
- **Dependências**: M1 (baseline), M5 (testes validam estrutura), Skills Etapa 6.
- **Critérios de aceite**: passa `validate_prompt_structure`; contém Few-shot; define persona; menciona formato Markdown/User Story; sem `TODO`.
- **Complexidade**: Alta. **Estimativa**: 5.
- **Riscos**: métricas baixas; over-engineering do prompt → iterar (M4).

## M3 — Push do prompt v2

- **Objetivo**: Publicar `{username}/bug_to_user_story_v2` **público** com metadados.
- **Escopo**: implementar `push_prompt_to_langsmith()`, `validate_prompt()`, `main()` em `src/push_prompts.py`; montar `ChatPromptTemplate` (system+user).
- **Entradas**: `prompts/bug_to_user_story_v2.yml`, `USERNAME_LANGSMITH_HUB`.
- **Saídas**: prompt publicado e verificável no dashboard.
- **Dependências**: M0, M2.
- **Critérios de aceite**: push retorna sucesso; prompt visível/público; metadados (tags, descrição, técnicas) presentes.
- **Complexidade**: Média. **Estimativa**: 2.
- **Riscos**: username errado; prompt privado → validar antes; flag público.

## M4 — Iteração & Avaliação

- **Objetivo**: Rodar `evaluate.py`, analisar métricas e iterar até 5/5 >= 0.8.
- **Escopo**: uso do pipeline pronto; ajustes no v2 (M2) + novo push (M3) por ciclo.
- **Entradas**: prompt v2 publicado, dataset, provider configurado.
- **Saídas**: STATUS APROVADO; scores registrados; tracing no LangSmith.
- **Dependências**: M3 (push feito).
- **Critérios de aceite**: `evaluate.py` retorna 0 (APROVADO); todas métricas >= 0.8.
- **Complexidade**: Alta (empírico). **Estimativa**: 4 (3–5 iterações).
- **Riscos**: rate limit; não-determinismo; custo → OpenAI/backoff.

## M5 — Testes de validação

- **Objetivo**: Implementar os 6 testes pytest sobre `prompts/bug_to_user_story_v2.yml`.
- **Escopo**: `test_prompt_has_system_prompt`, `test_prompt_has_role_definition`, `test_prompt_mentions_format`, `test_prompt_has_few_shot_examples`, `test_prompt_no_todos`, `test_minimum_techniques`.
- **Entradas**: YAML v2.
- **Saídas**: suíte pytest verde.
- **Dependências**: M2.
- **Critérios de aceite**: `pytest tests/test_prompts.py` 6/6 passando.
- **Complexidade**: Baixa. **Estimativa**: 2.
- **Riscos**: acoplamento a strings específicas → usar heurísticas robustas.

## M6 — Documentação & Entregável

- **Objetivo**: README com "Técnicas Aplicadas (Fase 2)", "Resultados Finais" e "Como Executar"; evidências no LangSmith.
- **Escopo**: seções no README, tabela v1×v2, link público, screenshots.
- **Entradas**: resultados de M4, técnicas de M2.
- **Saídas**: README atualizado; repositório público.
- **Dependências**: M2, M4.
- **Critérios de aceite**: 3 seções presentes; link/screenshots; tabela comparativa.
- **Complexidade**: Média. **Estimativa**: 2.
- **Riscos**: evidências ausentes → capturar durante M4.

---

## Grafo de dependências

```text
M0 ─► M1 ─► M2 ─► M3 ─► M4 ─► M6
                 └► M5 ┘
```
