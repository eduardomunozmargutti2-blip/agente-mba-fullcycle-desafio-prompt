# Skills de Prompt Engineering (Etapa 6)

Uma Skill por técnica identificada no repositório `C:\git\mba-ia-prompt-engineering`. Cada documento segue o template: Objetivo, Quando utilizar, Quando não utilizar, Benefícios, Limitações, Estrutura recomendada, Template reutilizável, Exemplo simples, Exemplo avançado, Fluxo de raciocínio esperado, Boas práticas, Erros comuns, Checklist, Relação com outras técnicas, Referências internas.

## Técnicas do Capítulo 1 — Tipos de Prompts
| # | Técnica | Skill | Fonte |
| --- | --- | --- | --- |
| 01 | Role Prompting | [01-role-prompting.md](01-role-prompting.md) | `1-tipos-de-prompts/0-Role-prompting.py` |
| 02 | Zero-shot | [02-zero-shot.md](02-zero-shot.md) | `1-tipos-de-prompts/1-zero-shot.py` |
| 03 | One/Few-shot | [03-few-shot.md](03-few-shot.md) | `1-tipos-de-prompts/2-one-few-shot.py` |
| 04 | Chain of Thought | [04-chain-of-thought.md](04-chain-of-thought.md) | `1-tipos-de-prompts/3-CoT.py` |
| 05 | CoT Self-consistency | [05-cot-self-consistency.md](05-cot-self-consistency.md) | `1-tipos-de-prompts/3.1-CoT-Self-consistency.py` |
| 06 | Tree of Thoughts | [06-tree-of-thoughts.md](06-tree-of-thoughts.md) | `1-tipos-de-prompts/4-ToT.py` |
| 07 | Skeleton of Thought | [07-skeleton-of-thought.md](07-skeleton-of-thought.md) | `1-tipos-de-prompts/5-SoT.py` |
| 08 | ReAct | [08-react.md](08-react.md) | `1-tipos-de-prompts/6-ReAct.py` |
| 09 | Prompt Chaining | [09-prompt-chaining.md](09-prompt-chaining.md) | `1-tipos-de-prompts/7-Prompt-channing.py` |
| 10 | Least-to-Most | [10-least-to-most.md](10-least-to-most.md) | `1-tipos-de-prompts/8-Least-to-most.py` |

## Técnicas do Capítulo 6 — Prompt Enriquecido
| # | Técnica | Skill | Fonte |
| --- | --- | --- | --- |
| 11 | ITER-RETGEN | [11-iter-retgen.md](11-iter-retgen.md) | `6-prompt-enriquecido/1-ITER_RETGEN.py` |
| 12 | Query Enrichment | [12-query-enrichment.md](12-query-enrichment.md) | `6-prompt-enriquecido/2-query-enrichment.py` |

## Observações
- O **Capítulo 7 — Evaluation** do repositório (evaluators, precision/recall/F1, pairwise, LangSmith/Langfuse) está documentado como prática de avaliação na Skill geral [Avaliação](../avaliacao.md), pois trata de medição e não de técnicas de prompting.
- O **Capítulo 4 — Workflow de Agentes** e o **Capítulo 5 — Versionamento** são padrões de orquestração/gestão; suas ideias aparecem nas Skills [Arquitetura](../arquitetura.md) e [LangSmith](../langsmith.md).
- Técnicas diretamente exigidas pelo README (Requisito 2): **Few-shot (obrigatório)** + ao menos uma entre **CoT, ToT, SoT, ReAct, Role Prompting**.
