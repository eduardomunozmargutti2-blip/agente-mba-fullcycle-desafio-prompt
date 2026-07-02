# PRP-06 — Documentação & Entregável

## Objetivo
Atualizar o `README.md` com as 3 seções obrigatórias e reunir evidências do LangSmith.

## Escopo
- Seção **A) Técnicas Aplicadas (Fase 2)**: técnicas escolhidas, justificativa, exemplos práticos.
- Seção **B) Resultados Finais**: link público do dashboard, screenshots, tabela v1×v2.
- Seção **C) Como Executar**: pré-requisitos, dependências, comandos por fase.

## Fora do escopo
- Alterar código-fonte.

## Referência README
**Entregável** (itens 1, 2, 3) e **Dicas Finais**.

## Dependências
PRP-02 (técnicas), PRP-04 (resultados/evidências).

## Pré-condições
- Avaliação APROVADA com evidências capturadas.

## Arquivos envolvidos
- `README.md` (editar seções finais).
- `docs/` (referenciar documentação de apoio).
- (opcional) `screenshots/` para evidências.

## Estratégia de implementação
1. Documentar Few-shot + técnica(s) adicional(is) com justificativa e trechos do v2.
2. Inserir tabela comparativa v1×v2 (métricas antes/depois).
3. Adicionar link público do dashboard e screenshots (dataset 15 exemplos, runs v2 >= 0.8, tracing de >= 3 exemplos).
4. Escrever passo a passo de execução (venv, install, pull, editar v2, push, evaluate, pytest).

## Fluxo esperado
Leitor consegue reproduzir o projeto lendo apenas o README.

## Estado esperado da aplicação
Repositório público com README completo e evidências.

## Critérios de aceite
- Seções A, B, C presentes e completas.
- Link público + screenshots + tabela comparativa.
- Comandos corretos (execução a partir da raiz).

## Casos de teste
- **T1**: seguir "Como Executar" do zero reproduz aprovação.
- **T2**: links/screenshots acessíveis.

## Plano de rollback
Reverter edições do README via git.

## Checklist
- [ ] Seção A (técnicas + justificativa + exemplos)
- [ ] Seção B (link + screenshots + tabela)
- [ ] Seção C (como executar)
- [ ] Evidências no LangSmith (dataset, runs, tracing)
- [ ] Repositório público
