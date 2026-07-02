# Técnica — ITER-RETGEN (Iterative Retrieval-Generation)

## Objetivo
Gerar um rascunho marcando lacunas (`[MISSING: ...]`), então iterar recuperando/gerando informação para preencher as lacunas até a resposta ficar completa.

## Quando utilizar
- Respostas que exigem completude progressiva sobre um tema.
- Enriquecimento iterativo de conteúdo técnico.

## Quando não utilizar
- Respostas curtas e completas em uma passada.
- Quando não há critério de "completo".

## Benefícios
- Cobertura crescente e controlada.
- Torna explícito o que falta.

## Limitações
- Múltiplas chamadas (custo/latência).
- Risco de loop sem progresso.

## Estrutura recomendada
draft (com lacunas) → gerar queries por lacuna → preencher → repetir; parar quando sem lacunas ou sem progresso.

## Template reutilizável
```text
1) Responda marcando detalhes ausentes como [MISSING: ...] (máx N).
2) Para cada [MISSING], forneça a informação real.
3) Reescreva substituindo os marcadores; não crie novos.
4) Repita até não haver [MISSING].
```

## Exemplo simples
Explicar um tema deixando 3 lacunas e preenchê-las em 1–2 rodadas.

## Exemplo avançado
Pipeline com `draft_chain`/`query_chain`/`fill_chain`/`expansion_chain`, controle de iterações e parada por falta de progresso (ver script).

## Fluxo de raciocínio esperado
Rascunha → identifica lacunas → recupera/gera → integra → verifica completude → itera.

## Boas práticas
- Limitar nº de lacunas por rodada.
- Detectar estagnação (sem progresso em N rodadas).

## Erros comuns
- Manter marcadores em vez de substituí-los.
- Adicionar lacunas indefinidamente.

## Checklist
- [ ] Marcação de lacunas
- [ ] Geração/preenchimento por lacuna
- [ ] Critério de parada

## Relação com outras técnicas
Combina **Prompt Chaining** + refinamento iterativo; parente de **Query Enrichment**.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\6-prompt-enriquecido\1-ITER_RETGEN.py`
