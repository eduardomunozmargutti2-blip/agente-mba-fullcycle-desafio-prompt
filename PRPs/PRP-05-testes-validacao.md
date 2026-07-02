# PRP-05 — Testes de Validação

## Objetivo
Implementar os 6 testes pytest em `tests/test_prompts.py` que validam a estrutura do prompt v2.

## Escopo
Os 6 testes exigidos pelo README, carregando `prompts/bug_to_user_story_v2.yml`.

## Fora do escopo
- Testar chamadas reais de LLM.
- Alterar `utils.py`.

## Referência README
**Requisito 5 — Testes de Validação**.

## Dependências
PRP-02 (v2 existente).

## Pré-condições
- `prompts/bug_to_user_story_v2.yml` presente e parseável.

## Arquivos envolvidos
- `tests/test_prompts.py` (implementar).
- `src/utils.py` (`validate_prompt_structure`) — usar.
- `prompts/bug_to_user_story_v2.yml` (entrada de teste).

## Estratégia de implementação
Carregar o YAML (helper `load_prompts`) e extrair o dict do prompt. Implementar:
1. `test_prompt_has_system_prompt` — `system_prompt` existe e não vazio.
2. `test_prompt_has_role_definition` — contém persona (ex.: "Você é", "Product Manager").
3. `test_prompt_mentions_format` — menciona "Markdown" ou padrão "Como um.../Eu quero.../Para que...".
4. `test_prompt_has_few_shot_examples` — contém marcadores de exemplo (ex.: "Exemplo", "Input/Output", múltiplas ocorrências).
5. `test_prompt_no_todos` — sem `TODO`/`[TODO]`.
6. `test_minimum_techniques` — `techniques_applied` (metadados) tem >= 2 itens.

## Fluxo esperado
`pytest tests/test_prompts.py` → 6 passed.

## Estado esperado da aplicação
Suíte verde; falha clara se v2 regredir estruturalmente.

## Critérios de aceite
- 6/6 testes passando com o v2 final.
- Testes falham corretamente para um v2 propositalmente inválido.

## Casos de teste (meta)
- **T1**: v2 válido → 6 passam.
- **T2**: remover Few-shot → `test_prompt_has_few_shot_examples` falha.
- **T3**: 1 técnica só → `test_minimum_techniques` falha.

## Plano de rollback
Reverter `tests/test_prompts.py` ao esqueleto.

## Checklist
- [ ] 6 testes implementados
- [ ] Heurísticas robustas (não frágeis)
- [ ] Passam com v2 final
- [ ] Falham com v2 inválido
