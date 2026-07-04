"""
Script para fazer push de prompts otimizados ao LangSmith Prompt Hub.

Este script:
1. Lê os prompts otimizados de prompts/bug_to_user_story_v2.yml
2. Valida os prompts
3. Faz push PÚBLICO para o LangSmith Hub
4. Adiciona metadados (tags, descrição, técnicas utilizadas)

SIMPLIFICADO: Código mais limpo e direto ao ponto.
"""

import os
import sys
from dotenv import load_dotenv
from langchain import hub
from langchain_core.prompts import ChatPromptTemplate
from utils import load_yaml, check_env_vars, print_section_header, validate_prompt_structure

load_dotenv()


def get_prompt_data(data: dict) -> dict:
    if "bug_to_user_story_v2" in data and isinstance(data["bug_to_user_story_v2"], dict):
        return data["bug_to_user_story_v2"]
    return data


def build_prompt_readme(prompt_data: dict) -> str:
    techniques = ", ".join(prompt_data.get("techniques_applied", []))
    tags = ", ".join(prompt_data.get("tags", []))

    return f"""# bug_to_user_story_v2

{prompt_data.get('description', 'Prompt otimizado para converter bugs em user stories.')}

## Técnicas aplicadas
{techniques}

## Tags
{tags}

## Uso esperado
Recebe `bug_report` e retorna uma User Story em Markdown com Critérios de Aceitação.
"""


def push_prompt_to_langsmith(prompt_name: str, prompt_data: dict) -> str:
    """
    Faz push do prompt otimizado para o LangSmith Hub (PÚBLICO).

    Args:
        prompt_name: Nome do prompt
        prompt_data: Dados do prompt

    Returns:
        URL do prompt publicado
    """
    template = ChatPromptTemplate.from_messages([
        ("system", prompt_data["system_prompt"]),
        ("user", prompt_data.get("user_prompt", "{bug_report}")),
    ])

    return hub.push(
        prompt_name,
        template,
        new_repo_is_public=True,
        new_repo_description=prompt_data.get("description", ""),
        readme=build_prompt_readme(prompt_data),
        tags=prompt_data.get("tags", []),
    )


def validate_prompt(prompt_data: dict) -> tuple[bool, list]:
    """
    Valida estrutura básica de um prompt (versão simplificada).

    Args:
        prompt_data: Dados do prompt

    Returns:
        (is_valid, errors) - Tupla com status e lista de erros
    """
    is_valid, errors = validate_prompt_structure(prompt_data)

    if not prompt_data.get("user_prompt", "").strip():
        errors.append("user_prompt está vazio")
    elif "{bug_report}" not in prompt_data["user_prompt"]:
        errors.append("user_prompt deve conter o placeholder {bug_report}")

    if prompt_data.get("version") != "v2":
        errors.append("version deve ser v2")

    return (len(errors) == 0, errors)


def main():
    """Função principal"""
    print_section_header("Push do Prompt Otimizado para LangSmith")

    if not check_env_vars(["LANGSMITH_API_KEY", "USERNAME_LANGSMITH_HUB"]):
        return 1

    prompt_file = "prompts/bug_to_user_story_v2.yml"
    prompt_data = load_yaml(prompt_file)
    if not prompt_data:
        return 1

    prompt_data = get_prompt_data(prompt_data)
    is_valid, errors = validate_prompt(prompt_data)
    if not is_valid:
        print("❌ Prompt inválido. Push cancelado.")
        for error in errors:
            print(f"   - {error}")
        return 1

    username = os.getenv("USERNAME_LANGSMITH_HUB")
    prompt_name = f"{username}/bug_to_user_story_v2"

    try:
        print(f"Publicando prompt público: {prompt_name}")
        prompt_url = push_prompt_to_langsmith(prompt_name, prompt_data)
        print("✓ Prompt publicado com sucesso")
        print(f"URL: {prompt_url}")
        print("Dashboard: https://smith.langchain.com/prompts")
        return 0
    except Exception as e:
        error_message = str(e)
        if "unauthorized" in error_message.lower() or "forbidden" in error_message.lower() or "401" in error_message or "403" in error_message:
            print("❌ Credenciais inválidas ou sem permissão para publicar no LangSmith Hub.")
        else:
            print(f"❌ Erro ao publicar prompt no LangSmith Hub: {error_message}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
