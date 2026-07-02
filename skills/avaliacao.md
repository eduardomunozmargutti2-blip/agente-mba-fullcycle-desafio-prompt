# Skill — Avaliação

## Objetivo
Entender e operar a avaliação por LLM-as-Judge com as 5 métricas e o critério de aprovação.

## Quando utilizar
- Ao rodar `evaluate.py` e interpretar scores.
- Ao decidir o que ajustar no prompt entre iterações.

## Quando não utilizar
- Para alterar `metrics.py`/`evaluate.py` (proibido).
- Para validar estrutura estática do prompt (ver Skill Testes).

## Métricas
- **Base** (LLM-as-Judge): F1-Score, Clarity, Precision.
- **Derivadas**: `helpfulness = (clarity + precision)/2`; `correctness = (f1 + precision)/2`.
- **Aprovação**: todas as 5 >= 0.8 **e** média >= 0.8.

## Boas práticas
- `temperature=0` no juiz.
- Analisar `reasoning` do juiz para diagnosticar.
- Focar na métrica mais baixa e sua causa raiz.
- Repetir avaliação para checar estabilidade.

## Más práticas
- Otimizar só a média (viola a regra 5/5).
- Ignorar o `reasoning`.
- Alterar dataset para "melhorar" scores.

## Exemplos
- Precision baixa em bugs complexos → reforçar preservação de contexto técnico no prompt.
- Clarity baixa → impor estrutura de saída (SoT/formato).

## Checklist
- [ ] 5/5 >= 0.8
- [ ] Média >= 0.8
- [ ] Causa das métricas baixas identificada
- [ ] Dataset intacto

## Referências
- `src/evaluate.py` (derivação e STATUS)
- `src/metrics.py` (juízes)
- `C:\git\mba-ia-prompt-engineering\7-evaluation`
