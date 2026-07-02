# Skill — Segurança

## Objetivo
Proteger segredos e reduzir riscos ao integrar APIs externas (LangSmith, OpenAI, Google).

## Quando utilizar
- Ao configurar `.env` e manipular chaves.
- Ao publicar prompts públicos no Hub.

## Quando não utilizar
- N/A — segurança é transversal e sempre aplicável.

## Boas práticas
- Manter chaves apenas no `.env` (já no `.gitignore`).
- Nunca logar/commitar `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `LANGSMITH_API_KEY`.
- Revisar o prompt público para não vazar dados sensíveis.
- Usar `check_env_vars` como guarda antes de chamadas remotas.
- Limitar custo (modelo `gpt-4o-mini` para resposta).

## Más práticas
- Hardcode de chaves no código ou nos YAML.
- Commit de `.env`.
- Publicar prompts com informações confidenciais.

## Exemplos
- `.gitignore` já ignora `.env`, `.env.local`.
- `get_llm` lê a chave do ambiente e falha com mensagem clara se ausente.

## Checklist
- [ ] `.env` fora do versionamento
- [ ] Sem segredos em logs/prompts
- [ ] Guardas de env antes de chamadas remotas
- [ ] Conteúdo público revisado

## Referências
- `.gitignore`, `.env.example`
- `src/utils.py` (`check_env_vars`, `get_llm`)
