# Técnica — Skeleton of Thought (SoT)

## Objetivo
Primeiro gerar o "esqueleto" (tópicos/estrutura) da resposta e depois expandir cada parte, garantindo organização e cobertura.

## Quando utilizar
- Respostas longas e estruturadas (ADR, planos, documentos, User Story com seções).
- Quando Clarity/estrutura são críticas.

## Quando não utilizar
- Respostas curtas e diretas.
- Quando a estrutura já é trivial.

## Benefícios
- Alta clareza e organização (bom para métrica Clarity).
- Reduz omissões.

## Limitações
- Duas fases → mais tokens.
- Esqueleto ruim compromete a expansão.

## Estrutura recomendada
Passo 1: só o esqueleto (bullets/headers). Passo 2: expandir cada item.

## Template reutilizável
```text
Siga a abordagem Skeleton of Thought:
Passo 1: gere apenas o esqueleto em {N} tópicos concisos.
Passo 2: expanda cada tópico com detalhes e exemplos.
```

## Exemplo simples
Otimizar SQL: 3–5 bullets no esqueleto e depois expandir cada um.

## Exemplo avançado
ADR PostgreSQL vs MongoDB: headers (Contexto, Decisão, Alternativas, Consequências, Referências) e então conteúdo por seção.

## Fluxo de raciocínio esperado
Planeja estrutura → valida cobertura → expande seções na ordem.

## Boas práticas
- Fixar as seções esperadas.
- Manter esqueleto enxuto antes de expandir.

## Erros comuns
- Expandir sem esqueleto.
- Esqueleto genérico demais.

## Checklist
- [ ] Esqueleto explícito
- [ ] Expansão por item
- [ ] Estrutura final clara

## Relação com outras técnicas
Complementa **CoT** (estrutura vs raciocínio); útil no formato da User Story do v2.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\5-SoT.py`
- README "Requisito 2" (Skeleton of Thought)
