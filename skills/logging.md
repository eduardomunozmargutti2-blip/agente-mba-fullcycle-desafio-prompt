# Skill — Logging

## Objetivo
Padronizar saídas de terminal e logs úteis para diagnóstico dos scripts CLI.

## Quando utilizar
- Ao implementar `pull_prompts.py`/`push_prompts.py`.
- Ao reportar progresso/erros de avaliação.

## Quando não utilizar
- Para observabilidade de runs LLM (ver Skill Observabilidade → tracing).
- Para logar segredos (nunca).

## Boas práticas
- Usar `print_section_header` para blocos e `format_score` para métricas.
- Mensagens de erro **acionáveis** (o que fazer a seguir), como em `pull_prompt_from_langsmith`.
- Indicar provider/modelo no início da execução.
- Códigos de saída coerentes (0 sucesso, 1 falha).

## Más práticas
- Stack traces crus para o usuário final.
- Logar chaves de API.
- Prints inconsistentes/sem contexto.

## Exemplos
```python
print_section_header("AVALIAÇÃO DE PROMPTS OTIMIZADOS")
print(f"  - F1-Score: {format_score(score, threshold=0.8)}")
```

## Checklist
- [ ] Cabeçalhos padronizados
- [ ] Erros acionáveis
- [ ] Sem segredos em log
- [ ] Código de saída correto

## Referências
- `src/utils.py` (`print_section_header`, `format_score`)
- `src/evaluate.py` (mensagens de erro)
