# Técnica — CoT com Self-consistency

## Objetivo
Gerar múltiplos caminhos de raciocínio e escolher a resposta mais consistente (voto majoritário), reduzindo erros aleatórios do CoT único.

## Quando utilizar
- Problemas com resposta objetiva e risco de erro pontual (ex.: contar queries N+1).
- Quando um único CoT é instável.

## Quando não utilizar
- Tarefas abertas sem "resposta correta" única.
- Orçamento de tokens/latência restrito.

## Benefícios
- Maior robustez/acurácia.
- Detecta incerteza (respostas divergentes).

## Limitações
- Custo N× (vários caminhos).
- Precisa de critério de agregação.

## Estrutura recomendada
Pedir K caminhos independentes + regra de agregação + tratamento de divergência.

## Template reutilizável
```text
{problema}
Gere {K} caminhos de raciocínio independentes. Ao final, resuma e escolha a resposta mais consistente, ignorando outliers.
Se houver {K} respostas diferentes, responda apenas: "Não há resposta consistente".
```

## Exemplo simples
3 caminhos para "quantas queries o loop executa?" e escolher a mais frequente.

## Exemplo avançado
Múltiplas derivações de uma decisão arquitetural e seleção da recomendação convergente.

## Fluxo de raciocínio esperado
Gera caminhos diversos → compara conclusões → vota/consolida → resposta final ou incerteza declarada.

## Boas práticas
- K ímpar (facilita maioria).
- Regra explícita para empate/divergência.

## Erros comuns
- Caminhos correlacionados (pouca diversidade).
- Não definir agregação.

## Checklist
- [ ] K caminhos definidos
- [ ] Critério de agregação
- [ ] Tratamento de divergência

## Relação com outras técnicas
Variação de **CoT**; parente de **ToT** (mais estruturado).

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\3.1-CoT-Self-consistency.py`
