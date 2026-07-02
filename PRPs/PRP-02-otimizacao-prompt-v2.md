# PRP-02 — Otimização do Prompt (v2)

## Objetivo
Criar `prompts/bug_to_user_story_v2.yml` otimizado para converter bugs em User Stories com qualidade suficiente para atingir >= 0.8 em todas as 5 métricas.

## Escopo
- `system_prompt` com: persona (Product Manager), regras explícitas, formato de saída (User Story + Critérios de Aceitação em Markdown), Few-shot (2–3 exemplos), tratamento de edge cases.
- `user_prompt` recebendo `{bug_report}`.
- Metadados: `description`, `version: v2`, `tags`, `techniques_applied` (>= 2).

## Fora do escopo
- Push (PRP-03) e avaliação (PRP-04).
- Alterar dataset ou arquivos prontos.

## Referência README
**Requisito 2 — Otimização do Prompt** e **Dicas Finais**.

## Dependências
PRP-01 (baseline v1), Skills Etapa 6 (técnicas), dataset como referência de estilo.

## Pré-condições
- v1 disponível para comparação.
- Skills de Few-shot, CoT e Role Prompting revisadas.

## Arquivos envolvidos
- `prompts/bug_to_user_story_v2.yml` (criar).
- `prompts/bug_to_user_story_v1.yml` (referência).
- `datasets/bug_to_user_story.jsonl` (referência de formato esperado).

## Estratégia de implementação
1. **Role Prompting**: definir persona ("Você é um Product Manager sênior...").
2. **Regras explícitas**: sempre formato "Como um... Eu quero... Para que..."; incluir seção "Critérios de Aceitação" em Given-When-Then; preservar contexto técnico de bugs complexos.
3. **Few-shot (obrigatório)**: 2–3 pares bug→user story inspirados no estilo do dataset (sem copiar exemplos de avaliação).
4. **CoT (recomendado)**: instruir raciocínio passo a passo internamente antes de emitir a User Story.
5. **Edge cases**: bug vago → pedir persona genérica plausível; múltiplos problemas → múltiplos critérios; incluir contexto técnico quando houver logs/endpoints.
6. **System vs User**: instruções/regras/exemplos no `system_prompt`; `{bug_report}` no `user_prompt`.
7. Declarar `techniques_applied: [few-shot, chain-of-thought, role-prompting]`.

## Fluxo esperado
Editar YAML → validar com `validate_prompt_structure` → seguir para push.

## Estado esperado da aplicação
`load_yaml("prompts/bug_to_user_story_v2.yml")` retorna dict válido; `validate_prompt_structure` → `(True, [])`.

## Critérios de aceite
- Passa `validate_prompt_structure` (campos `description`, `system_prompt`, `version`; sem `TODO`; >= 2 técnicas).
- Contém persona, formato Markdown/User Story, Few-shot e edge cases.
- Placeholders `{bug_report}` corretos.

## Casos de teste
Cobertos por PRP-05 (6 testes). Adicionalmente:
- **T1**: YAML parseável.
- **T2**: `validate_prompt_structure` True.
- **T3**: contém >= 2 blocos de exemplo (Few-shot).

## Plano de rollback
Excluir/arquivar `v2.yml` e recriar; manter versões anteriores em histórico git para comparar métricas por iteração.

## Checklist
- [ ] Persona definida
- [ ] Regras explícitas
- [ ] Formato User Story + Critérios (Markdown)
- [ ] Few-shot 2–3 exemplos
- [ ] Edge cases tratados
- [ ] System vs User adequados
- [ ] `techniques_applied` >= 2
- [ ] Sem `TODO`
