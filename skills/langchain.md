# Skill — LangChain

## Objetivo
Usar LangChain corretamente para templates de prompt, chains e integração com o Hub neste projeto.

## Quando utilizar
- Montar `ChatPromptTemplate` (system/user).
- Compor chain `prompt | llm` e `| StrOutputParser()`.
- Fazer `hub.pull` / `hub.push` de prompts.

## Quando não utilizar
- Para lógica que não envolve LLM (use Python puro).
- Para orquestração de grafos complexos (fora do escopo; LangGraph não é usado aqui).

## Boas práticas
- Colocar instruções/regras no `system` e a entrada variável no `user`.
- Usar `temperature=0` para reprodutibilidade.
- Validar placeholders (`{bug_report}`) antes do push.
- Reaproveitar `ChatPromptTemplate.from_messages`.

## Más práticas
- Duplicar `{bug_report}` em system e user (erro do v1).
- Injetar exemplos Few-shot no `user` em vez do `system`.
- Misturar versões incompatíveis de `langchain-*`.

## Exemplos
```python
from langchain_core.prompts import ChatPromptTemplate
tmpl = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("user", "{bug_report}"),
])
chain = tmpl | llm  # llm de get_llm()
answer = chain.invoke({"bug_report": bug}).content
```

## Checklist
- [ ] System vs User corretos
- [ ] Placeholders consistentes
- [ ] `temperature=0`
- [ ] Versões de dependências alinhadas (`requirements.txt`)

## Referências
- `src/evaluate.py` (`prompt_template | llm`)
- `requirements.txt` (langchain 0.3.13)
- `C:\git\mba-ia-prompt-engineering\1-tipos-de-prompts` (exemplos)
