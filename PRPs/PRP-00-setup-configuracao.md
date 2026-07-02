# PRP-00 — Setup & Configuração

> Pré-requisito de todos os demais PRPs. Não referenciado como "Requisito" numerado do README, mas exigido pela seção **VirtualEnv** e **Ordem de execução**.

## Objetivo
Preparar ambiente Python e credenciais para executar pull/push/evaluate.

## Escopo
- Criar/ativar `venv`.
- Instalar `requirements.txt`.
- Criar `.env` a partir de `.env.example` e preencher chaves.
- Escolher provider (`openai` ou `google`).

## Fora do escopo
- Qualquer alteração de código-fonte.
- Publicação de prompts.

## Referência README
Seções "Tecnologias obrigatórias", "OpenAI/Gemini", "VirtualEnv para Python", "Ordem de execução".

## Dependências
Nenhuma.

## Pré-condições
- Python 3.9+ instalado.
- Conta LangSmith + chave; chave OpenAI e/ou Google.

## Arquivos envolvidos
- `requirements.txt` (ler), `.env.example` (copiar), `.env` (criar — não versionar).

## Estratégia de implementação
1. `python -m venv venv` e ativar (`venv\Scripts\activate` no Windows).
2. `pip install -r requirements.txt`.
3. Copiar `.env.example` → `.env`.
4. Preencher `LANGSMITH_API_KEY`, `USERNAME_LANGSMITH_HUB` e a chave do provider.
5. Definir `LLM_PROVIDER`/`LLM_MODEL`/`EVAL_MODEL`.

## Fluxo esperado
Ambiente ativo → dependências instaladas → `.env` válido.

## Estado esperado da aplicação
Scripts importáveis; `check_env_vars([...])` retorna True para o provider escolhido.

## Critérios de aceite
- `python -c "import langchain, langsmith, yaml, dotenv"` sem erro.
- `.env` com chaves não vazias do provider ativo e `USERNAME_LANGSMITH_HUB` definido.

## Casos de teste
- **T1**: import das libs OK.
- **T2**: rodar `python src/evaluate.py` sem chaves → mensagem de variáveis faltando (guardas de `check_env_vars`).

## Plano de rollback
Remover `venv/` e `.env`; recriar do zero.

## Checklist
- [ ] `venv` criado e ativo
- [ ] Dependências instaladas
- [ ] `.env` preenchido (provider + LangSmith + username)
- [ ] Provider escolhido documentado
