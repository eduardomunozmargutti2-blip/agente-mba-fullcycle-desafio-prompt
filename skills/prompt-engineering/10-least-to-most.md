# Técnica — Least-to-Most Prompting

## Objetivo
Decompor um problema em subproblemas ordenados do mais simples ao mais complexo, resolvendo e acumulando soluções até integrar tudo.

## Quando utilizar
- Design/planejamento incremental (ex.: projetar um URL shortener).
- Problemas com dependências entre partes.

## Quando não utilizar
- Tarefas atômicas.
- Quando não há decomposição natural.

## Benefícios
- Progresso visível e verificável.
- Reduz complexidade percebida.

## Limitações
- Requer boa decomposição inicial.
- Mais verboso.

## Estrutura recomendada
Listar subproblemas (checklist) → resolver um a um marcando `[x]` → combinar em solução final.

## Template reutilizável
```text
Use Least-to-Most:
1. Liste os subproblemas como checklist ([ ]/[x]).
2. Resolva cada um, marcando como [x] e escrevendo a solução abaixo.
3. Combine tudo em um design final integrado.
Restrições: {restrições}
```

## Exemplo simples
Listar subproblemas de um serviço e resolver do menor ao maior.

## Exemplo avançado
URL shortener em Go: geração de código, endpoints, store em memória, validação, escalabilidade — resolvidos em ordem e integrados.

## Fluxo de raciocínio esperado
Ordena subproblemas → resolve incrementalmente → integra soluções.

## Boas práticas
- Checklist visível atualizado.
- Ordenar por dependência/dificuldade.

## Erros comuns
- Decompor mal (itens sobrepostos).
- Não integrar ao final.

## Checklist
- [ ] Subproblemas listados
- [ ] Resolução incremental
- [ ] Integração final

## Relação com outras técnicas
Parente de **Prompt Chaining** (aqui em um só prompt) e de **CoT** estruturado.

## Referências internas do projeto
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts\8-Least-to-most.py`
