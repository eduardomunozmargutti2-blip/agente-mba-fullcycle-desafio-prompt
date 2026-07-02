# tasks/

Tarefas acionáveis e rastreáveis para implementação (por devs e agentes de IA).

- [backlog.md](backlog.md) — backlog priorizado (ID, título, descrição, prioridade, dependências, critério de aceite, estimativa, PRP).

## Rastreabilidade
Cada tarefa referencia o **PRP** correspondente, que por sua vez referencia o **Requisito do README** e os **arquivos envolvidos** (ver `docs/01-requisitos-matriz.md`).

## Como usar (Windsurf/agente)
1. Escolher a próxima tarefa P0 sem dependências pendentes.
2. Abrir o PRP citado e as Skills referenciadas.
3. Implementar, validar pelos critérios de aceite e marcar concluída.
4. Não alterar arquivos "prontos" (`evaluate.py`, `metrics.py`, `utils.py`, dataset).
