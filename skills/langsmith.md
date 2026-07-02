# Skill — LangSmith

## Objetivo
Operar LangSmith para Prompt Hub, datasets, avaliação e tracing neste desafio.

## Quando utilizar
- Publicar/baixar prompts (`hub.push`/`hub.pull`).
- Criar dataset de avaliação a partir do `.jsonl`.
- Inspecionar runs/tracing para debug.

## Quando não utilizar
- Como armazenamento de segredos.
- Para lógica de negócio local (use arquivos/ut’s).

## Boas práticas
- Definir `LANGSMITH_TRACING=true` e `LANGSMITH_ENDPOINT` no `.env`.
- Publicar o prompt v2 **público** e confirmar no dashboard antes de avaliar.
- Reusar dataset existente (idempotência) como faz `create_evaluation_dataset`.
- Usar o **tracing** como principal ferramenta de debug de prompts.

## Más práticas
- Avaliar prompt não publicado (pull falha).
- Recriar datasets duplicados a cada run.
- Esquecer `USERNAME_LANGSMITH_HUB` (nome do prompt fica errado).

## Exemplos
```python
from langsmith import Client
client = Client()
client.create_dataset(dataset_name="...-eval")
client.create_example(dataset_id=..., inputs={...}, outputs={...})
```

## Checklist
- [ ] `LANGSMITH_API_KEY` e `USERNAME_LANGSMITH_HUB` configurados
- [ ] Tracing habilitado
- [ ] Prompt v2 público e verificado
- [ ] Dataset com 15 exemplos criado

## Referências
- `src/evaluate.py` (Client, datasets, pull)
- `.env.example`
- [LangSmith Docs](https://docs.smith.langchain.com/)
