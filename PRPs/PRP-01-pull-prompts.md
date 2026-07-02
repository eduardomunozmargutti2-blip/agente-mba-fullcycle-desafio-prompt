# PRP-01 — Pull do Prompt Inicial

## Objetivo
Implementar `src/pull_prompts.py` para baixar `leonanluppi/bug_to_user_story_v1` do LangSmith Hub e salvar em `prompts/bug_to_user_story_v1.yml`.

## Escopo
- Corpo de `pull_prompts_from_langsmith()` e `main()`.
- Serialização do template puxado para YAML (usar `save_yaml`).

## Fora do escopo
- Otimização do prompt (PRP-02).
- Push (PRP-03).

## Referência README
**Requisito 1 — Pull do Prompt inicial do LangSmith** e **Ordem de execução → 1**.

## Dependências
PRP-00 (env e libs).

## Pré-condições
- `LANGSMITH_API_KEY` configurada.
- Acesso ao handle público `leonanluppi/bug_to_user_story_v1`.

## Arquivos envolvidos
- `src/pull_prompts.py` (implementar).
- `src/utils.py` (`save_yaml`, `check_env_vars`, `print_section_header`) — usar, não alterar.
- `prompts/bug_to_user_story_v1.yml` (saída; já existe — D3).

## Estratégia de implementação
1. `check_env_vars(["LANGSMITH_API_KEY"])`.
2. `prompt = hub.pull("leonanluppi/bug_to_user_story_v1")`.
3. Extrair `system`/`user` do `ChatPromptTemplate` (mensagens/`template`).
4. Montar dict `{description, system_prompt, user_prompt, version, tags}`.
5. `save_yaml(data, "prompts/bug_to_user_story_v1.yml")`.
6. `main()` retorna 0/1 e imprime cabeçalho e resultado.

## Fluxo esperado
`python src/pull_prompts.py` → conecta → pull → salva YAML → "✓".

## Estado esperado da aplicação
`prompts/bug_to_user_story_v1.yml` presente e legível por `load_yaml`.

## Critérios de aceite
- Script retorna 0 em sucesso.
- Arquivo gerado contém `system_prompt` não vazio.
- Erro claro (404/credenciais) tratado sem stack trace cru.

## Casos de teste
- **T1**: pull com credenciais válidas gera YAML.
- **T2**: sem `LANGSMITH_API_KEY` → mensagem de erro e código 1.
- **T3**: handle inexistente → mensagem "não encontrado".

## Plano de rollback
`git checkout -- prompts/bug_to_user_story_v1.yml` (restaura baseline incluso) e reverter `pull_prompts.py`.

## Checklist
- [ ] `check_env_vars` aplicado
- [ ] `hub.pull` do handle correto
- [ ] Serialização system/user
- [ ] `save_yaml` na rota correta
- [ ] Tratamento de erro e código de saída
