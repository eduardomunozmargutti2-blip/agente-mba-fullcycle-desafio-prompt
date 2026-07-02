# Skill — Arquitetura

## Objetivo
Guiar decisões de arquitetura para um pipeline CLI de otimização/avaliação de prompts (pull → otimizar → push → avaliar) com serviços externos (LangSmith Hub, LLMs).

## Quando utilizar
- Ao desenhar/alterar o fluxo entre scripts `src/` e serviços externos.
- Ao decidir onde colocar responsabilidades (config, IO, LLM, métricas).
- Ao avaliar trade-offs (fonte única de prompt, multi-provider, derivação de métricas).

## Quando não utilizar
- Para ajustes triviais de texto de prompt (ver Skill Prompt Engineering).
- Para detalhes de teste isolado (ver Skill Testes).

## Boas práticas
- Manter **camadas claras**: CLI → utils/metrics → serviços → dados locais.
- **Fonte única de verdade** para prompt avaliado (LangSmith Hub).
- Isolar acesso a LLM em factory (`get_llm`/`get_eval_llm`).
- Configuração exclusivamente via `.env`.
- Documentar decisões como ADRs curtas (contexto, decisão, trade-off).

## Más práticas
- Duplicar leitura de prompt em vários pontos.
- Hardcode de chaves/modelos no código.
- Acoplar métricas a um provider específico.
- Misturar apresentação (prints) com lógica de negócio.

## Exemplos
- **Bom**: `evaluate.py` puxa v2 do Hub e usa `get_llm()` sem saber o provider.
- **Ruim**: instanciar `ChatOpenAI` diretamente dentro de cada métrica.

## Checklist
- [ ] Responsabilidades separadas por camada
- [ ] Fonte única do prompt
- [ ] Config via `.env`
- [ ] LLM atrás de factory
- [ ] Decisões registradas

## Referências
- `docs/02-arquitetura.md`
- `src/evaluate.py`, `src/utils.py`
