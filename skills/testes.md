# Skill — Testes

## Objetivo
Implementar testes pytest que validam a estrutura do prompt v2 (Requisito 5).

## Quando utilizar
- Ao implementar `tests/test_prompts.py`.
- Como gate antes de push/entrega.

## Quando não utilizar
- Para testar chamadas reais de LLM (custo/instabilidade).
- Para validar métricas de avaliação (isso é o pipeline `evaluate.py`).

## Boas práticas
- Carregar o YAML uma vez (helper) e reutilizar.
- Heurísticas robustas (case-insensitive, múltiplos sinônimos) para persona/formato/few-shot.
- Reaproveitar `validate_prompt_structure` quando fizer sentido.
- Testes determinísticos e rápidos.

## Más práticas
- Depender de strings exatas frágeis.
- Testes que exigem rede/credenciais.
- Ignorar casos de falha (v2 inválido deve reprovar).

## Exemplos
```python
def test_minimum_techniques():
    data = load_prompts("prompts/bug_to_user_story_v2.yml")["bug_to_user_story_v2"]
    assert len(data.get("techniques_applied", [])) >= 2
```

## Checklist
- [ ] 6 testes exigidos implementados
- [ ] Sem dependência de rede
- [ ] Passam com v2 final
- [ ] Falham com v2 inválido

## Referências
- `tests/test_prompts.py`
- `src/utils.py` (`validate_prompt_structure`)
- README "Requisito 5"
