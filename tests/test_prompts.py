"""
Testes automatizados para validação de prompts.
"""
import re
import sys
from pathlib import Path

import pytest
import yaml

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils import validate_prompt_structure

PROMPT_V2_PATH = Path(__file__).parent.parent / "prompts" / "bug_to_user_story_v2.yml"


def load_prompts(file_path: str):
    """Carrega prompts do arquivo YAML."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


@pytest.fixture(scope="module")
def prompt():
    """Carrega o prompt v2 otimizado uma vez por módulo."""
    assert PROMPT_V2_PATH.exists(), f"Prompt não encontrado: {PROMPT_V2_PATH}"
    return load_prompts(str(PROMPT_V2_PATH))


class TestPrompts:
    def test_prompt_has_system_prompt(self, prompt):
        """Verifica se o campo 'system_prompt' existe e não está vazio."""
        assert "system_prompt" in prompt, "Campo 'system_prompt' ausente no YAML"
        system_prompt = prompt["system_prompt"]
        assert isinstance(system_prompt, str), "'system_prompt' deve ser uma string"
        assert system_prompt.strip(), "'system_prompt' não pode estar vazio"

    def test_prompt_has_role_definition(self, prompt):
        """Verifica se o prompt define uma persona (ex: "Você é um Product Manager")."""
        system_prompt = prompt.get("system_prompt", "").lower()
        has_persona = "você é" in system_prompt or "voce e" in system_prompt
        has_role = "product manager" in system_prompt
        assert has_persona and has_role, (
            "O prompt deve definir uma persona explícita (ex.: 'Você é um Product Manager')"
        )

    def test_prompt_mentions_format(self, prompt):
        """Verifica se o prompt exige formato Markdown ou User Story padrão."""
        system_prompt = prompt.get("system_prompt", "").lower()
        mentions_markdown = "markdown" in system_prompt
        mentions_user_story = "eu quero" in system_prompt and "para que" in system_prompt
        assert mentions_markdown or mentions_user_story, (
            "O prompt deve exigir formato Markdown ou o padrão de User Story "
            "('Como... eu quero... para que...')"
        )

    def test_prompt_has_few_shot_examples(self, prompt):
        """Verifica se o prompt contém exemplos de entrada/saída (técnica Few-shot)."""
        system_prompt = prompt.get("system_prompt", "")
        example_markers = len(re.findall(r"exemplo\s*\d+", system_prompt, re.IGNORECASE))
        has_io_pattern = (
            "bug report" in system_prompt.lower()
            and "resposta:" in system_prompt.lower()
        )
        assert example_markers >= 2 and has_io_pattern, (
            "O prompt deve conter pelo menos 2 exemplos few-shot com entrada e saída"
        )

    def test_prompt_no_todos(self, prompt):
        """Garante que você não esqueceu nenhum `[TODO]` no texto."""
        content = yaml.safe_dump(prompt, allow_unicode=True)
        assert "TODO" not in content, "O prompt ainda contém marcadores TODO"
        assert "[TODO]" not in content, "O prompt ainda contém marcadores [TODO]"

    def test_minimum_techniques(self, prompt):
        """Verifica (através dos metadados do yaml) se pelo menos 2 técnicas foram listadas."""
        techniques = prompt.get("techniques_applied", [])
        assert isinstance(techniques, list), "'techniques_applied' deve ser uma lista"
        assert len(techniques) >= 2, (
            f"Mínimo de 2 técnicas requeridas, encontradas: {len(techniques)}"
        )


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
