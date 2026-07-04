# Evidências do Projeto

Este diretório concentra evidências coletadas durante a implementação dos PRPs.

## PRP-00 — Setup e Configuração

Status: concluído.

Evidências disponíveis:
- Ambiente virtual criado e dependências instaladas.
- `.env` configurado localmente com credenciais do usuário.

Observação: `.env` não deve ser versionado nem anexado como evidência por conter segredos.

## PRP-01 — Pull do Prompt Inicial

Status: concluído.

Evidências disponíveis:
- `src/pull_prompts.py` implementado.
- `prompts/bug_to_user_story_v1.yml` gerado/atualizado a partir do prompt público `leonanluppi/bug_to_user_story_v1`.
- Execução local reportada como funcional pelo usuário.

## PRP-02 — Otimização do Prompt v2

Status: concluído.

Evidências disponíveis:
- `prompts/bug_to_user_story_v2.yml` criado.
- Validação local executada com `validate_prompt_structure` retornando `(True, [])`.
- Prompt contém persona, regras explícitas, formato Markdown, Few-shot, Chain of Thought interno e Role Prompting.

## PRP-03 — Push do Prompt Otimizado

Status: concluído.

Prompt publicado:
- https://smith.langchain.com/prompts/bug_to_user_story_v2/fdefa272?organizationId=35d41865-162f-4de8-8204-69a96fee78cd

Imagem de evidência:

![Evidência do push do prompt v2](./evidencia-push.png)

Evidências disponíveis:
- `src/push_prompts.py` implementado.
- Push público realizado para `eduardo-margutti/bug_to_user_story_v2`.
- URL pública do prompt disponível.
- Print do prompt publicado salvo em `docs/evidencias/evidencia-push.png`.

## PRP-04 — Iteração & Avaliação

Status: em andamento.

### Iteração 1

Resultado informado pelo usuário:

- Helpfulness: 0.64
- Correctness: 0.66
- F1-Score: 0.56
- Clarity: 0.52
- Precision: 0.76
- Média geral: 0.6285
- Status: REPROVADO

Análise:
- `Clarity` baixa indica resposta possivelmente verbosa ou com estrutura diferente da referência.
- `F1-Score` baixo indica baixo recall em relação aos elementos esperados nas respostas de referência.
- `Precision` perto do limite, mas ainda abaixo, indica que o prompt deve preservar menos ruído e evitar detalhes não inferidos.

Ajuste aplicado para Iteração 2:
- Removidos títulos com `###` para aproximar a saída do dataset.
- Formato final simplificado para `User Story` + `Critérios de Aceitação` + contexto adicional apenas quando aplicável.
- Regras reforçadas para gerar 5 a 7 critérios cobrindo contexto, ação, resultado esperado e validações.
- Regras reforçadas para não inventar detalhes e preservar somente informações técnicas explícitas.

### Iteração 2

Resultado informado pelo usuário:

- Helpfulness: 0.85
- Correctness: 0.75
- F1-Score: 0.71
- Clarity: 0.92
- Precision: 0.79
- Média geral: 0.8030
- Status: REPROVADO

Análise:
- `Clarity` e `Helpfulness` já aprovados; o novo formato resolveu o problema de estrutura.
- `Correctness`, `F1-Score` e `Precision` ainda abaixo indicam ruído/informação extra frente ao ground truth.
- Ao comparar com `datasets/bug_to_user_story.jsonl`, casos simples têm apenas User Story + ~5 critérios, sem seção técnica. O prompt adicionava seção técnica em todos os casos, reduzindo precision e F1.

Ajuste aplicado para Iteração 3:
- Critérios ajustados para 4 a 6 (normalmente 5), alinhados ao ground truth.
- Seção adicional passa a ser condicional: só quando o relato traz detalhes técnicos explícitos (logs, HTTP, endpoints, métricas, severidade).
- Exemplo 1 substituído por caso simples do próprio domínio, sem seção técnica.
- Reforço para não inventar causas/soluções na seção adicional.

### Iteração 3

Resultado informado pelo usuário:

- Helpfulness: 0.84
- Correctness: 0.80
- F1-Score: 0.77
- Clarity: 0.86
- Precision: 0.83
- Média geral: 0.8215
- Status: REPROVADO (apenas F1-Score abaixo de 0.8)

Análise:
- Todas as métricas aprovadas exceto `F1-Score`.
- Como `Precision` (0.83) passou e `F1` não, o gargalo é `recall`: a saída deixa de cobrir elementos presentes na referência.
- Exemplos com F1 mais baixo (2, 4, 5, 10) omitiam pontos como mensagem de erro explicando formato, atualização em tempo real e confirmação visual.

Ajuste aplicado para Iteração 4:
- Padronizados 5 critérios para relatos simples e 5-6 para detalhados.
- Definida ordem fixa de cobertura: contexto, ação, resultado corrigido, feedback visível e validação de consistência.
- Seção técnica passa a incluir todos os dados técnicos citados no relato para elevar completude (recall) sem inventar dados.

### Análise profunda do pilar F1-Score

Como o F1 é calculado (`src/metrics.py:67-148`):
- LLM-as-Judge compara a resposta gerada com a `reference` do dataset.
- Precision interna: fração da resposta gerada que é correta/relevante (penaliza info extra ou inventada).
- Recall interno: fração da resposta esperada presente na gerada (penaliza omissões).
- F1 = 2·P·R / (P+R).

Impacto duplo (`src/evaluate.py:216-229`):
- Só há 3 métricas base: F1, Clarity, Precision.
- `correctness = (f1_score + precision) / 2` e `helpfulness = (clarity + precision) / 2`.
- Portanto o F1 também determina a Correctness; é o gargalo de maior alavancagem.

Diagnóstico dos scores por exemplo (Iteração 3):
- F1 baixo concentrado em casos simples (ex. 2=0.65; 4,5,10=0.69; 1,3,7,8,9=0.75).
- Casos complexos (13,14,15) já em 1.00/0.80/0.90.
- Causa: nos casos simples os 2 últimos critérios estavam genéricos, enquanto a referência usa validações específicas do domínio, reduzindo recall.

Correção eficiente aplicada:
- Critérios (4) e (5) agora devem ser validações específicas e concretas derivadas do bug, proibindo frases genéricas.
- Fraseado enxuto para espelhar a densidade da referência (melhora precision interna do F1).
- Persona flexibilizada para permitir "Como o sistema..." quando o comportamento é do backend.
- Adicionados dois few-shots de casos simples (validação de email e contagem de dashboard) para ancorar o padrão específico.

### Iteração Final (APROVADO)

Resultado do `python src/evaluate.py` (provider OpenAI, `gpt-4o-mini` + `gpt-4o`):

- Helpfulness: 0.86
- Correctness: 0.82
- F1-Score: 0.81
- Clarity: 0.88
- Precision: 0.84
- Média geral: 0.8412
- Status: APROVADO — todas as 5 métricas >= 0.8

Evidências:
- Prompt público: https://smith.langchain.com/prompts/bug_to_user_story_v2/94a8488b?organizationId=35d41865-162f-4de8-8204-69a96fee78cd
- Screenshot da avaliação: `docs/evidencias/evaluator.png`

## PRP-05 — Testes de Validação

Status: concluído.

- Implementados os 6 testes exigidos em `tests/test_prompts.py`, carregando `prompts/bug_to_user_story_v2.yml`.
- Testes: `test_prompt_has_system_prompt`, `test_prompt_has_role_definition`, `test_prompt_mentions_format`, `test_prompt_has_few_shot_examples`, `test_prompt_no_todos`, `test_minimum_techniques`.
- Resultado: `pytest tests/test_prompts.py` → 6 passed.

Comando de verificação:

```powershell
python -m pytest tests/test_prompts.py -v
```

## Evidências ainda pendentes

As evidências abaixo dependem da conclusão dos próximos ciclos:

- PRP-04: tracing detalhado de pelo menos 3 exemplos (captura de tela do dashboard LangSmith).
- PRP-06: seção final no `README.md` com técnicas aplicadas, resultados finais, tabela v1 vs v2 e como executar.
