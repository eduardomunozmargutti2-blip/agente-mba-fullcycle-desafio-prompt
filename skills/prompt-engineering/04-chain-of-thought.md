# Técnica — Chain of Thought (CoT)

## Objetivo
Induzir o modelo a raciocinar passo a passo antes da resposta final, melhorando tarefas que exigem análise.

## Quando utilizar
- Análise de bugs, lógica, contagem, decisões multi-fator.
- Quando a resposta direta erra por "pular etapas".

## Quando não utilizar
- Tarefas triviais (adiciona custo/latência).
- Quando não se deseja expor o raciocínio (peça só a resposta final).

## Benefícios
- Melhora precisão em raciocínio.
- Facilita auditoria via tracing.

## Limitações
- Mais tokens/latência.
- Raciocínio verboso pode confundir se não separar a resposta final.

## Estrutura recomendada
Instrução "pense passo a passo" + separador de resposta final ("Answer:").

## Template reutilizável
```text
{tarefa}
Pense passo a passo sobre {aspectos}. Ao final, dê apenas a resposta após "Answer:".
```

## Exemplo simples
"Quantos 'r' há em 'strawberry'? Explique letra a letra e dê o resultado após 'Answer:'."

## Exemplo avançado
Para bug complexo: raciocinar sobre persona, ação, benefício, critérios e contexto técnico, e só então emitir a User Story final.

## Fluxo de raciocínio esperado
Decompõe → raciocina por etapas → consolida → emite resposta final delimitada.

## Boas práticas
- Delimitar a resposta final.
- Manter o raciocínio interno conciso.
- Combinar com Few-shot que também mostrem raciocínio.

## Erros comuns
- Não separar raciocínio da resposta.
- Usar CoT onde zero-shot bastaria.

## Checklist
- [ ] Instrução de passo a passo
- [ ] Resposta final delimitada
- [ ] Uso justificado pela complexidade

## Relação com outras técnicas
Extensões: **Self-consistency**, **ToT**, **Least-to-most**. Combina com **Few-shot**.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\3-CoT.py`
- README "Dicas Finais" (CoT p/ análise de bugs)
