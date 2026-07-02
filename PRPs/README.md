# PRPs — Índice (ordem do README)

Os PRPs seguem **exatamente** a ordem dos requisitos do `README.md`.

| Ordem | PRP | Módulo | Requisito README | Depende de |
| --- | --- | --- | --- | --- |
| 0 | [PRP-00 Setup & Configuração](PRP-00-setup-configuracao.md) | M0 | Pré-requisito (VirtualEnv/Ordem) | — |
| 1 | [PRP-01 Pull do prompt inicial](PRP-01-pull-prompts.md) | M1 | Req. 1 | PRP-00 |
| 2 | [PRP-02 Otimização do prompt v2](PRP-02-otimizacao-prompt-v2.md) | M2 | Req. 2 | PRP-01 |
| 3 | [PRP-03 Push do prompt otimizado](PRP-03-push-prompts.md) | M3 | Req. 3 | PRP-02 |
| 4 | [PRP-04 Iteração & Avaliação](PRP-04-iteracao-avaliacao.md) | M4 | Req. 4 | PRP-03 |
| 5 | [PRP-05 Testes de validação](PRP-05-testes-validacao.md) | M5 | Req. 5 | PRP-02 |
| 6 | [PRP-06 Documentação & Entregável](PRP-06-documentacao-entregavel.md) | M6 | Entregável | PRP-02, PRP-04 |

Cada PRP contém: Objetivo, Escopo, Fora do Escopo, Referência README, Dependências, Pré-condições, Arquivos envolvidos, Estratégia de implementação, Fluxo esperado, Estado esperado, Critérios de aceite, Casos de teste, Plano de rollback e Checklist.
