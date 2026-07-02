# Skill — Estrutura do Projeto

## Objetivo
Documentar a organização de pastas/arquivos e o papel de cada um.

## Quando utilizar
- Ao localizar onde implementar/alterar algo.
- Ao onboardar um dev/agente novo.

## Quando não utilizar
- N/A — referência estrutural.

## Estrutura
```text
├── .env.example / .env        # config
├── requirements.txt           # deps
├── README.md                  # SOURCE OF TRUTH
├── prompts/                   # v1 (incluso), v2 (criar)
├── datasets/                  # bug_to_user_story.jsonl (15 exemplos)
├── src/                       # pull/push (implementar), evaluate/metrics/utils (prontos)
├── tests/                     # test_prompts.py (implementar)
├── docs/                      # documentação (etapas 0-3,7)
├── PRPs/                      # planos por módulo (ordem do README)
├── skills/                    # skills reutilizáveis (gerais + prompt-engineering)
└── tasks/                     # backlog/tarefas por fase
```

## Boas práticas
- Implementar apenas o que o README pede: `pull_prompts.py`, `v2.yml`, `push_prompts.py`, `test_prompts.py`, seções do README.
- Não alterar `evaluate.py`, `metrics.py`, `utils.py`, dataset.
- Manter docs sincronizados com o código.

## Más práticas
- Criar arquivos fora da estrutura esperada.
- Alterar arquivos prontos.

## Exemplos
- Novo prompt → `prompts/`; novo plano → `PRPs/`; nova técnica documentada → `skills/prompt-engineering/`.

## Checklist
- [ ] Arquivo no diretório correto
- [ ] "Prontos" preservados
- [ ] Docs atualizados

## Referências
- README "Estrutura obrigatória do projeto"
- `docs/00-analise-inicial.md`
