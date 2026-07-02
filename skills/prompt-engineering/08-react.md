# Técnica — ReAct (Reasoning + Acting)

## Objetivo
Alternar "Thought" (raciocínio), "Action" (passo/verificação) e "Observation" (resultado) até "Final Answer", para tarefas investigativas.

## Quando utilizar
- Debug passo a passo, análise que requer checagens sequenciais.
- Decisões com verificação incremental (ex.: escolher meio de transporte).

## Quando não utilizar
- Sem ferramentas/observações reais e sem necessidade de investigação.
- Tarefas de resposta imediata.

## Benefícios
- Transparência do processo investigativo.
- Reduz alucinação ao ancorar em observações.

## Limitações
- Verboso.
- Risco de "ações"/observações inventadas se não houver contexto real.

## Estrutura recomendada
Ciclos `Thought → Action → Observation` e `Final Answer` ao fim; proibir fabricar dados.

## Template reutilizável
```text
Use o estilo ReAct: alterne "Thought:", "Action:", "Observation:".
Não invente informações fora do contexto fornecido.
Conclua com "Final Answer:".
Context: {contexto}
```

## Exemplo simples
Debug de `POST /products` que retorna 500, raciocinando sobre o handler fornecido.

## Exemplo avançado
Planejar viagem com orçamento/opções: avaliar voo/trem/carro com observações e recomendar.

## Fluxo de raciocínio esperado
Pensa → age/verifica → observa → repete → conclui, sempre ancorado no contexto.

## Boas práticas
- Proibir fabricação ("não use logs se não forem fornecidos").
- Delimitar `Final Answer`.

## Erros comuns
- Inventar observações.
- Loops sem conclusão.

## Checklist
- [ ] Ciclos Thought/Action/Observation
- [ ] Proibição de fabricar dados
- [ ] Final Answer explícita

## Relação com outras técnicas
Estende **CoT** com ações; pode usar **ToT** para escolher entre hipóteses.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\6-ReAct.py`
- README "Requisito 2" (ReAct)
