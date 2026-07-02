# PRP-03 — Push do Prompt Otimizado

## Objetivo
Implementar `src/push_prompts.py` para validar e publicar `{username}/bug_to_user_story_v2` **público** no LangSmith Hub, com metadados.

## Escopo
- Corpo de `validate_prompt()`, `push_prompt_to_langsmith()`, `main()`.
- Montagem de `ChatPromptTemplate` (system + user) a partir do YAML.

## Fora do escopo
- Avaliação (PRP-04).
- Edição do conteúdo do prompt (PRP-02).

## Referência README
**Requisito 3 — Push e Avaliação** e **Ordem de execução → 3**.

## Dependências
PRP-00, PRP-02 (YAML v2 pronto).

## Pré-condições
- `LANGSMITH_API_KEY` e `USERNAME_LANGSMITH_HUB` configurados.
- `prompts/bug_to_user_story_v2.yml` válido.

## Arquivos envolvidos
- `src/push_prompts.py` (implementar).
- `src/utils.py` (`load_yaml`, `check_env_vars`, `validate_prompt_structure`, `print_section_header`).
- `prompts/bug_to_user_story_v2.yml` (entrada).

## Estratégia de implementação
1. `check_env_vars(["LANGSMITH_API_KEY", "USERNAME_LANGSMITH_HUB"])`.
2. `load_yaml` do v2 e extrair o dict interno (`bug_to_user_story_v2`).
3. `validate_prompt()` — reaproveitar `validate_prompt_structure`.
4. Montar `ChatPromptTemplate.from_messages([("system", system_prompt), ("user", user_prompt)])`.
5. `hub.push(f"{username}/bug_to_user_story_v2", template, ...)` com flag público e metadados (tags, descrição, técnicas).
6. `main()` retorna 0/1 e imprime link do dashboard.

## Fluxo esperado
`python src/push_prompts.py` → valida → push público → imprime URL do prompt.

## Estado esperado da aplicação
Prompt visível e público em `https://smith.langchain.com/prompts`; disponível para `hub.pull` em `evaluate.py`.

## Critérios de aceite
- Validação bloqueia push de prompt inválido.
- Push retorna sucesso e URL.
- Prompt marcado como público com metadados.

## Casos de teste
- **T1**: v2 válido → push OK.
- **T2**: v2 com `TODO` → validação falha, sem push.
- **T3**: sem `USERNAME_LANGSMITH_HUB` → erro e código 1.

## Plano de rollback
Despublicar/privar o prompt no dashboard; reverter `push_prompts.py`. Versões antigas permanecem no histórico do Hub.

## Checklist
- [ ] `check_env_vars`
- [ ] `load_yaml` v2
- [ ] `validate_prompt`
- [ ] `ChatPromptTemplate` system+user
- [ ] `hub.push` público + metadados
- [ ] URL impressa e código de saída
