# Skill — Convenções

## Objetivo
Manter consistência de estilo, nomes e execução no projeto.

## Quando utilizar
- Ao escrever qualquer código/documento novo.

## Quando não utilizar
- N/A — convenções são transversais.

## Boas práticas
- **Idioma**: português no domínio (prompts, mensagens, docs).
- Executar scripts **da raiz** (`python src/<script>.py`).
- Prompts em **YAML** com campos: `description`, `system_prompt`, `user_prompt`, `version`, `tags`, `techniques_applied`.
- Nomear prompt no Hub como `{username}/bug_to_user_story_v2`.
- Reusar helpers de `utils.py` em vez de reimplementar.
- Não alterar arquivos marcados como "pronto".

## Más práticas
- Rodar scripts de dentro de `src/` (quebra imports).
- Inventar novos formatos de YAML.
- Duplicar utilitários existentes.

## Exemplos
- Estrutura do YAML espelha `bug_to_user_story_v1.yml` acrescida de `techniques_applied` na v2.

## Checklist
- [ ] Execução a partir da raiz
- [ ] YAML no formato padrão
- [ ] Reuso de `utils.py`
- [ ] Arquivos "prontos" intactos

## Referências
- `docs/00-analise-inicial.md` (D6)
- `prompts/bug_to_user_story_v1.yml`
