# Técnica — One-shot / Few-shot Learning

## Objetivo
Fornecer 1 (one-shot) ou vários (few-shot) exemplos de entrada→saída para ensinar formato e comportamento por demonstração. **Obrigatória** no prompt v2.

## Quando utilizar
- Quando o formato de saída importa (User Story + Critérios).
- Classificação/transformação com padrão claro.

## Quando não utilizar
- Tarefas triviais (zero-shot basta).
- Quando exemplos introduzem viés/contaminação (não copiar dataset de avaliação).

## Benefícios
- Grande ganho de consistência e formato.
- Reduz ambiguidade sem instruções extensas.

## Limitações
- Consome tokens.
- Exemplos ruins/ambíguos degradam a saída.

## Estrutura recomendada
Instrução → 2–3 exemplos rotulados → nova entrada a resolver.

## Template reutilizável
```text
{instrução}
Exemplo 1:
Entrada: {in1}
Saída: {out1}
Exemplo 2:
Entrada: {in2}
Saída: {out2}
Agora resolva:
Entrada: {input}
Saída:
```

## Exemplo simples
Classificar severidade de log com 3 exemplos (ERROR/WARNING/INFO) e depois classificar um novo caso.

## Exemplo avançado
2–3 pares bug→User Story completos (persona, ação, benefício, critérios) antes do `{bug_report}` real.

## Fluxo de raciocínio esperado
Infere o padrão dos exemplos → generaliza → aplica ao novo caso mantendo o formato.

## Boas práticas
- Exemplos representativos e diversos (simples/médio/complexo).
- Formato idêntico ao desejado.
- Incluir 1 edge case como exemplo.

## Erros comuns
- Exemplos contraditórios/ambíguos.
- Copiar exemplos do dataset de avaliação (overfitting/contaminação).
- Colocar exemplos no `user` em vez do `system`.

## Checklist
- [ ] >= 2 exemplos
- [ ] Formato consistente
- [ ] Diversidade de casos
- [ ] Sem contaminação do dataset

## Relação com outras técnicas
Combina com **Role Prompting** e **CoT**; base do v2.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\2-one-few-shot.py`
- `prompts/bug_to_user_story_v2.yml`
- README "Requisito 2" (Few-shot obrigatório)
