# Técnica — Zero-shot Prompting

## Objetivo
Pedir a tarefa diretamente, sem exemplos, confiando no conhecimento pré-treinado do modelo.

## Quando utilizar
- Tarefas simples/comuns e bem especificadas.
- Prototipagem rápida e baseline de comparação.

## Quando não utilizar
- Formatos de saída específicos/estruturados (use Few-shot).
- Tarefas ambíguas ou de raciocínio complexo (use CoT).

## Benefícios
- Simples, barato, rápido.
- Menos tokens.

## Limitações
- Saída pouco previsível em formato.
- Frágil em tarefas de nicho.

## Estrutura recomendada
Instrução clara + restrição de formato explícita.

## Template reutilizável
```text
{instrução da tarefa}. Responda apenas com {formato/restrição}.
```

## Exemplo simples
"Qual a capital do Brasil? Responda apenas com o nome da cidade."

## Exemplo avançado
"Identifique a intenção do usuário no texto a seguir e responda em uma frase: {texto}."

## Fluxo de raciocínio esperado
Interpreta a instrução → responde diretamente no formato pedido.

## Boas práticas
- Adicionar restrição de formato ("responda apenas com...").
- Ser específico para reduzir variação.

## Erros comuns
- Instrução vaga → resposta divagante.
- Esperar formato rígido sem exemplo.

## Checklist
- [ ] Instrução específica
- [ ] Restrição de formato
- [ ] Adequada à complexidade

## Relação com outras técnicas
É o baseline; evolui para **Few-shot** e **CoT** quando a qualidade não basta.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\1-zero-shot.py`
- `skills/prompt-engineering.md`
