# Técnica — Role Prompting

## Objetivo
Definir uma persona/papel explícito para o modelo, condicionando tom, profundidade e vocabulário da resposta.

## Quando utilizar
- Quando o público-alvo ou o estilo importa (ex.: "Product Manager sênior").
- Para elevar a qualidade e consistência de saídas de domínio.

## Quando não utilizar
- Tarefas triviais de fato único (a persona vira ruído).
- Quando a persona induz vieses indesejados.

## Benefícios
- Respostas mais alinhadas ao contexto e ao público.
- Consistência de tom e formato.

## Limitações
- Persona mal calibrada degrada a resposta.
- Pode aumentar verbosidade.

## Estrutura recomendada
- `system`: papel + contexto + restrições de estilo.
- `user`: a tarefa concreta.

## Template reutilizável
```text
[system] Você é um {papel} especialista em {domínio}. Escreva de forma {estilo}.
[user] {tarefa}
```

## Exemplo simples
`system`: "Você é um professor universitário de ciência da computação, técnico e formal." `user`: "Explique recursão em 50 palavras."

## Exemplo avançado
`system`: "Você é um Product Manager sênior que converte bugs em User Stories no formato Como/Eu quero/Para que, com Critérios de Aceitação Given-When-Then." `user`: "{bug_report}".

## Fluxo de raciocínio esperado
Assume a persona → aplica normas de estilo/formato → produz saída no registro definido.

## Boas práticas
- Persona específica e relevante ao domínio.
- Combinar com regras de formato e Few-shot.

## Erros comuns
- "Você é um assistente" (genérico demais).
- Persona conflitante com o formato pedido.

## Checklist
- [ ] Papel específico
- [ ] Contexto/estilo definidos
- [ ] Coerente com o formato de saída

## Relação com outras técnicas
Base para o v2; combina com **Few-shot** e **CoT**.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\0-Role-prompting.py`
- `prompts/bug_to_user_story_v2.yml` (persona)
- `skills/prompt-engineering.md`
