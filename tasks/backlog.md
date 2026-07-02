# Backlog de Tarefas

> Itens acionáveis derivados dos PRPs e do roadmap, na ordem do README. Prioridade: P0 (crítico/bloqueante) > P1 > P2. Estimativa em pontos ideais.

| ID | Título | Descrição | Prioridade | Dependências | Critério de aceite | Estimativa | PRP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-001 | Criar venv e instalar deps | `venv` + `pip install -r requirements.txt` | P0 | — | Imports OK | 0.5 | PRP-00 |
| T-002 | Configurar `.env` | Copiar `.env.example`, preencher chaves + `USERNAME_LANGSMITH_HUB` | P0 | T-001 | `check_env_vars` passa | 0.5 | PRP-00 |
| T-003 | Implementar `pull_prompts_from_langsmith()` | Conectar, `hub.pull` v1, serializar | P0 | T-002 | Retorna dict/valida | 1 | PRP-01 |
| T-004 | Salvar v1 em YAML | `save_yaml` na rota correta | P0 | T-003 | Arquivo com `system_prompt` | 0.5 | PRP-01 |
| T-005 | `main()` do pull + erros | Códigos de saída + mensagens acionáveis | P1 | T-003 | Script retorna 0/1 | 0.5 | PRP-01 |
| T-006 | Redigir `system_prompt` v2 | Persona + regras + formato | P0 | T-004 | Contém persona/formato | 2 | PRP-02 |
| T-007 | Adicionar Few-shot v2 | 2–3 exemplos originais | P0 | T-006 | >=2 exemplos | 1 | PRP-02 |
| T-008 | Edge cases + CoT v2 | Tratamento de casos + raciocínio | P1 | T-006 | Regras de edge case | 1 | PRP-02 |
| T-009 | Metadados v2 | `description`, `version`, `tags`, `techniques_applied>=2` | P0 | T-006 | `validate_prompt_structure` True | 0.5 | PRP-02 |
| T-010 | Implementar `validate_prompt()` | Reusar `validate_prompt_structure` | P0 | T-009 | Bloqueia inválido | 0.5 | PRP-03 |
| T-011 | Implementar push público | `ChatPromptTemplate` + `hub.push` público + metadados | P0 | T-010 | Prompt público visível | 1 | PRP-03 |
| T-012 | `main()` do push + URL | Logs + URL do dashboard | P1 | T-011 | Imprime URL | 0.5 | PRP-03 |
| T-013 | Rodar avaliação inicial | `python src/evaluate.py` | P0 | T-011 | Executa 15 exemplos | 0.5 | PRP-04 |
| T-014 | Analisar métricas baixas | Ler `reasoning`, identificar causa | P0 | T-013 | Causa documentada | 1 | PRP-04 |
| T-015 | Iterar prompt até 5/5>=0.8 | Ajustar v2 → push → reavaliar (3–5x) | P0 | T-014 | STATUS APROVADO | 2 | PRP-04 |
| T-016 | Capturar evidências | Tracing >=3 exemplos + screenshots | P1 | T-015 | Evidências salvas | 0.5 | PRP-04/06 |
| T-017 | Implementar 6 testes pytest | Testes de estrutura do v2 | P0 | T-009 | 6/6 passam | 2 | PRP-05 |
| T-018 | README seção A (Técnicas) | Técnicas + justificativa + exemplos | P1 | T-015 | Seção completa | 0.5 | PRP-06 |
| T-019 | README seção B (Resultados) | Link + screenshots + tabela v1×v2 | P1 | T-016 | Seção completa | 0.5 | PRP-06 |
| T-020 | README seção C (Como Executar) | Passo a passo da raiz | P1 | T-015 | Seção completa | 0.5 | PRP-06 |
| T-021 | Tornar repositório público | Publicar fork no GitHub | P2 | T-018..T-020 | Repo público | 0.5 | PRP-06 |

## Ordem sugerida de execução
T-001 → T-002 → T-003 → T-004 → T-005 → T-006 → T-007 → T-008 → T-009 → (T-017 em paralelo) → T-010 → T-011 → T-012 → T-013 → T-014 → T-015 → T-016 → T-018 → T-019 → T-020 → T-021
