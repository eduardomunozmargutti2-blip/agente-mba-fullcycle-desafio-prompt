# Técnica — Tree of Thoughts (ToT)

## Objetivo
Explorar múltiplas hipóteses/ramos de raciocínio, avaliar cada um e escolher o melhor, para decisões com trade-offs.

## Quando utilizar
- Diagnóstico com várias causas possíveis (ex.: latência de API).
- Decisões de design/arquitetura com trade-offs (custo, escala, complexidade).

## Quando não utilizar
- Tarefas de resposta única e direta.
- Quando o custo de explorar ramos não compensa.

## Benefícios
- Considera alternativas antes de decidir.
- Justificativa comparativa explícita.

## Limitações
- Verboso e caro.
- Requer critérios de avaliação claros.

## Estrutura recomendada
Gerar >=3 ramos → avaliar cada um por critérios → comparar → escolher + próxima ação.

## Template reutilizável
```text
{problema}
Pense em modo Árvore de Pensamentos:
- Gere ao menos 3 opções.
- Para cada uma, avalie {critérios} passo a passo.
- Compare os ramos e escolha o melhor trade-off.
- Finalize com "Final Answer: " + a opção escolhida.
```

## Exemplo simples
3 causas prováveis de latência em `/users`, verificação de cada e hipótese primária.

## Exemplo avançado
3 arquiteturas para processar milhões de imagens/dia, avaliadas por escalabilidade/custo/complexidade, com escolha justificada.

## Fluxo de raciocínio esperado
Ramifica hipóteses → pontua ramos → poda → decide → recomenda ação.

## Boas práticas
- Definir critérios de avaliação.
- Exigir conclusão única final.

## Erros comuns
- Listar opções sem compará-las.
- Não concluir com decisão.

## Checklist
- [ ] >=3 ramos
- [ ] Critérios de avaliação
- [ ] Comparação e decisão final

## Relação com outras técnicas
Generaliza **CoT/Self-consistency**; pode alimentar **ReAct**.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\4-ToT.py`
- README "Requisito 2" (Tree of Thought)
