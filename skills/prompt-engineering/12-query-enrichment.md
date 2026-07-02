# Técnica — Query Enrichment

## Objetivo
Transformar uma query vaga em uma pergunta detalhada, identificando informações faltantes e gerando clarificações até reunir todo o contexto necessário.

## Quando utilizar
- Entradas incompletas do usuário (ex.: "Revise meu PR").
- Antes de tarefas que exigem contexto completo.

## Quando não utilizar
- Query já completa e específica.
- Fluxos totalmente não interativos sem fonte de esclarecimento.

## Benefícios
- Reduz ambiguidade antes de gastar tokens na tarefa principal.
- Extrai entidades e sub-tarefas estruturadas.

## Limitações
- Pode exigir interação (rounds).
- Definir "campos obrigatórios" corretamente é chave.

## Estrutura recomendada
Definir campos obrigatórios → LLM detecta faltantes → gera clarificações (JSON) → coleta respostas → reescreve query natural.

## Template reutilizável
```text
Você é um assistente de refinamento de queries.
Campos obrigatórios: {lista}.
Saída STRICT JSON: {is_complex, sub_queries[], clarifications[], entities[]}.
Só zere clarifications quando TODOS os campos estiverem presentes.
```

## Exemplo simples
"Revise meu PR" → pergunta ID do PR, repositório, branch...

## Exemplo avançado
`QueryEnricher` com `EnrichmentConfig` (campos requeridos), `JsonOutputParser(EnrichedQuery)` e reescrita para linguagem natural (ver script).

## Fluxo de raciocínio esperado
Analisa query → mapeia lacunas → pergunta → integra respostas → produz query enriquecida.

## Boas práticas
- Saída em JSON estrito validável (Pydantic).
- Não encerrar cedo (todos os campos exigidos).

## Erros comuns
- Zerar clarificações prematuramente.
- Extrair entidades não fornecidas.

## Checklist
- [ ] Campos obrigatórios definidos
- [ ] JSON estrito
- [ ] Clarificações até completar
- [ ] Reescrita natural

## Relação com outras técnicas
Complementa **ITER-RETGEN**; útil antes de **Prompt Chaining**.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\6-prompt-enriquecido\2-query-enrichment.py`
