# Skill — Prompt Engineering (geral)

## Objetivo
Orientar a construção do prompt v2 (Bug → User Story) com especificidade, contexto e persona.

## Quando utilizar
- Ao criar/otimizar `prompts/bug_to_user_story_v2.yml`.
- Ao diagnosticar métricas baixas na avaliação.

## Quando não utilizar
- Para mudanças de infraestrutura/arquitetura.
- Para lógica de teste (ver Skill Testes).

## Boas práticas
- **Persona** clara (Product Manager sênior).
- **Instruções específicas** e **regras explícitas** de formato (Como/Eu quero/Para que + Critérios).
- **Few-shot** obrigatório (2–3 exemplos representativos).
- Tratar **edge cases** (bug vago, múltiplos problemas, contexto técnico).
- Separar **System vs User**.
- Ver Skills específicas em `skills/prompt-engineering/`.

## Más práticas
- Instruções vagas ("crie uma user story").
- Zero exemplos.
- Copiar exemplos do dataset de avaliação (contaminação).
- Prompt gigante e redundante.

## Exemplos
- **Ruim (v1)**: sem persona, sem exemplos, `{bug_report}` duplicado.
- **Bom (v2)**: persona + regras + 3 exemplos + edge cases + formato Markdown.

## Checklist
- [ ] Persona definida
- [ ] Regras explícitas
- [ ] Few-shot (>=2)
- [ ] Edge cases
- [ ] System/User corretos
- [ ] `techniques_applied` >= 2

## Referências
- `prompts/bug_to_user_story_v1.yml`
- `skills/prompt-engineering/` (técnicas individuais)
- README "Requisito 2" e "Dicas Finais"
