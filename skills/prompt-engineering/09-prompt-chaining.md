# Técnica — Prompt Chaining

## Objetivo
Encadear múltiplos prompts/etapas onde a saída de um alimenta o próximo, decompondo um problema em um pipeline.

## Quando utilizar
- Fluxos multi-etapa (spec → schema → rotas → commit).
- Quando etapas se beneficiam de modelos/parâmetros distintos.

## Quando não utilizar
- Tarefa resolvível em uma única chamada.
- Quando latência acumulada é proibitiva.

## Benefícios
- Modularidade e depuração por etapa.
- Permite modelo/temperatura por etapa.

## Limitações
- Propagação de erros entre etapas.
- Mais orquestração e latência.

## Estrutura recomendada
Definir cada etapa como `PromptTemplate | llm | StrOutputParser()` e invocar em sequência passando saídas.

## Template reutilizável
```python
step1 = PromptTemplate.from_template("...{spec}...") | llm1 | StrOutputParser()
step2 = PromptTemplate.from_template("...{schema_json}...") | llm2 | StrOutputParser()
schema = step1.invoke({"spec": spec})
routes = step2.invoke({"schema_json": schema})
```

## Exemplo simples
spec → schema JSON (uma etapa) e schema → rotas (outra etapa).

## Exemplo avançado
Pipeline de 3 etapas com modelos diferentes gerando schema, handlers Go e mensagem de commit.

## Fluxo de raciocínio esperado
Cada etapa resolve um subproblema focado; o contexto flui adiante formatado.

## Boas práticas
- Contratos claros de entrada/saída por etapa (ex.: JSON).
- Validar saída intermediária antes de repassar.

## Erros comuns
- Passar texto não estruturado entre etapas.
- Uma etapa fazer coisas demais.

## Checklist
- [ ] Etapas com responsabilidade única
- [ ] Contratos de I/O definidos
- [ ] Validação intermediária

## Relação com outras técnicas
Aparência prática do pipeline deste projeto (pull→push→evaluate); complementa **Least-to-most**.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\7-Prompt-channing.py`
- `src/evaluate.py` (`prompt | llm`)
