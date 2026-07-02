# PRP-04 — Iteração & Avaliação

## Objetivo
Executar `src/evaluate.py`, analisar as 5 métricas e iterar (3–5 ciclos) no prompt v2 até **todas >= 0.8**.

## Escopo
- Uso do pipeline pronto de avaliação (não alterar).
- Ciclo: ajustar v2 (PRP-02) → push (PRP-03) → avaliar → analisar.

## Fora do escopo
- Modificar `evaluate.py`/`metrics.py`/dataset.

## Referência README
**Requisito 4 — Iteração** e **Critério de Aprovação**.

## Dependências
PRP-03 (prompt publicado).

## Pré-condições
- Prompt v2 público no Hub.
- Provider configurado (atenção ao rate limit do Gemini).

## Arquivos envolvidos
- `src/evaluate.py`, `src/metrics.py` (usar).
- `datasets/bug_to_user_story.jsonl` (entrada).
- `prompts/bug_to_user_story_v2.yml` (ajustado por iteração).

## Estratégia de implementação
1. `python src/evaluate.py` → observar F1/Clarity/Precision e derivadas.
2. Identificar métrica mais baixa e causa provável:
   - **F1/Precision baixos** → resposta incompleta/alucinada → reforçar regras/Few-shot.
   - **Clarity baixo** → estrutura confusa → reforçar formato/SoT.
3. Editar v2 (PRP-02), refazer push (PRP-03), reavaliar.
4. Repetir até APROVADO; capturar evidências (tracing, scores) para PRP-06.

## Fluxo esperado
Avaliação imprime STATUS por prompt e RESUMO FINAL; código 0 quando aprovado.

## Estado esperado da aplicação
`evaluate.py` retorna 0; dataset `-eval` criado no LangSmith; runs com tracing.

## Critérios de aceite
- Helpfulness, Correctness, F1, Clarity, Precision todas >= 0.8.
- Média >= 0.8.
- Evidências disponíveis no dashboard.

## Casos de teste
- **T1**: avaliação executa sobre os 15 exemplos sem exceção.
- **T2**: STATUS APROVADO com 5/5 >= 0.8.
- **T3**: reprovação lista métricas abaixo do limite.

## Plano de rollback
Voltar à versão anterior do v2 (git) que teve melhores scores e republicar.

## Checklist
- [ ] Avaliação executada
- [ ] Métricas analisadas por iteração
- [ ] Ajustes documentados
- [ ] 5/5 >= 0.8 atingido
- [ ] Evidências capturadas
