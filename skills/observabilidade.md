# Skill — Observabilidade

## Objetivo
Usar o tracing do LangSmith para entender e depurar o comportamento dos prompts e avaliadores.

## Quando utilizar
- Durante iterações (PRP-04) para inspecionar entradas/saídas do LLM.
- Ao coletar evidências para o entregável (tracing de >= 3 exemplos).

## Quando não utilizar
- Como substituto de testes estáticos do prompt.
- Para métricas offline puramente locais.

## Boas práticas
- `LANGSMITH_TRACING=true` e `LANGSMITH_PROJECT` definidos.
- Nomear projeto de forma reconhecível.
- Revisar o run do juiz para ver o `reasoning` que gerou o score.
- Capturar screenshots dos runs aprovados para o README.

## Más práticas
- Rodar avaliação sem tracing e perder rastreabilidade.
- Não vincular runs ao projeto correto.

## Exemplos
- Ver no trace por que uma resposta recebeu Precision baixa (alucinação apontada no reasoning).

## Checklist
- [ ] Tracing ativo
- [ ] Projeto definido
- [ ] Runs do juiz inspecionados
- [ ] Evidências capturadas (>= 3 traces)

## Referências
- `.env.example` (`LANGSMITH_TRACING`, `LANGSMITH_PROJECT`)
- README "Evidências no LangSmith"
