# Documentação do Projeto — Índice

> `README.md` (raiz) é a **Source of Truth**. Esta documentação organiza e prepara a implementação seguindo rigorosamente a ordem do README.

## Estrutura da documentação
```text
docs/    # Análise, requisitos, arquitetura, decomposição, roadmap
PRPs/    # Um PRP por módulo, na ordem do README
skills/  # Skills reutilizáveis (gerais + técnicas de prompt engineering)
tasks/   # Backlog priorizado e rastreável
```

## Etapas (ordem do processo)
| Etapa | Documento |
| --- | --- |
| 0 — Análise Inicial | [docs/00-analise-inicial.md](00-analise-inicial.md) |
| 1 — Requisitos (matriz) | [docs/01-requisitos-matriz.md](01-requisitos-matriz.md) |
| 2 — Arquitetura | [docs/02-arquitetura.md](02-arquitetura.md) |
| 3 — Decomposição em módulos | [docs/03-decomposicao-modulos.md](03-decomposicao-modulos.md) |
| 4 — PRPs | [PRPs/README.md](../PRPs/README.md) |
| 5 — Skills gerais | [skills/README.md](../skills/README.md) |
| 6 — Skills de Prompt Engineering | [skills/prompt-engineering/README.md](../skills/prompt-engineering/README.md) |
| 7 — Roadmap | [docs/07-roadmap.md](07-roadmap.md) |
| — Backlog de tarefas | [tasks/backlog.md](../tasks/backlog.md) |

## Rastreabilidade Requisito → PRP → Tarefa
| Requisito README | Módulo | PRP | Tarefas |
| --- | --- | --- | --- |
| Pré-requisito (setup) | M0 | PRP-00 | T-001, T-002 |
| Req. 1 — Pull | M1 | PRP-01 | T-003..T-005 |
| Req. 2 — Otimização | M2 | PRP-02 | T-006..T-009 |
| Req. 3 — Push | M3 | PRP-03 | T-010..T-012 |
| Req. 4 — Iteração/Avaliação | M4 | PRP-04 | T-013..T-016 |
| Req. 5 — Testes | M5 | PRP-05 | T-017 |
| Entregável — Documentação | M6 | PRP-06 | T-018..T-021 |

## Divergências código × README
Registradas em [docs/00-analise-inicial.md, seção 8](00-analise-inicial.md). O README sempre prevalece.
