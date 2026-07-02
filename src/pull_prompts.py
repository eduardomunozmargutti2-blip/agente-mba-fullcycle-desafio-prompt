"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/bug_to_user_story_v1.yml

SIMPLIFICADO: Usa serialização nativa do LangChain para extrair prompts.
"""

import sys
from datetime import date
from dotenv import load_dotenv
from langchain import hub
from utils import save_yaml, check_env_vars, print_section_header

load_dotenv()


def extract_prompt_templates(prompt):
    system_prompt = ""
    user_prompt = ""

    for message in getattr(prompt, "messages", []):
        template = getattr(getattr(message, "prompt", message), "template", "")
        message_type = getattr(message, "_prompt_type", None) or getattr(message, "type", "")

        if message_type == "system" or message.__class__.__name__.lower().startswith("system"):
            system_prompt = template
        elif message_type in {"human", "user"} or message.__class__.__name__.lower().startswith("human"):
            user_prompt = template

    if not system_prompt and hasattr(prompt, "template"):
        system_prompt = prompt.template

    return system_prompt.strip(), user_prompt.strip()


def pull_prompts_from_langsmith():
    prompt_handle = "leonanluppi/bug_to_user_story_v1"
    output_path = "prompts/bug_to_user_story_v1.yml"

    print(f"Fazendo pull do prompt: {prompt_handle}")
    prompt = hub.pull(prompt_handle)
    system_prompt, user_prompt = extract_prompt_templates(prompt)

    if not system_prompt:
        raise ValueError("Prompt baixado sem system_prompt válido.")

    data = {
        "description": "Prompt inicial para converter bug reports em user stories.",
        "system_prompt": system_prompt,
        "user_prompt": user_prompt,
        "version": "v1",
        "created_at": date.today().isoformat(),
        "source": prompt_handle,
        "tags": ["baseline", "bug-report", "user-story", "langsmith-hub"],
    }

    if not save_yaml(data, output_path):
        raise RuntimeError(f"Não foi possível salvar o prompt em {output_path}.")

    print(f"✓ Prompt salvo em {output_path}")
    return data


def main():
    """Função principal"""
    print_section_header("Pull do Prompt Inicial do LangSmith")

    if not check_env_vars(["LANGSMITH_API_KEY"]):
        return 1

    try:
        pull_prompts_from_langsmith()
        return 0
    except Exception as e:
        error_message = str(e)
        if "404" in error_message or "not found" in error_message.lower():
            print("❌ Prompt não encontrado no LangSmith Hub: leonanluppi/bug_to_user_story_v1")
        elif "unauthorized" in error_message.lower() or "forbidden" in error_message.lower() or "401" in error_message or "403" in error_message:
            print("❌ Credenciais inválidas ou sem permissão para acessar o LangSmith.")
        else:
            print(f"❌ Erro ao fazer pull do prompt: {error_message}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
