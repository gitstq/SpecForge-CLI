"""
AI Prompt Generator for SpecForge-CLI.

Converts specification documents into optimized prompts for various
AI coding assistants: Claude, Cursor, Copilot, Windsurf, and general use.
"""

from typing import Optional

from specforge.models import SpecDocument
from specforge.utils import Messages, print_success


class PromptGenerator:
    """
    Generates AI-ready prompts from specification documents.

    Each target AI tool has a tailored prompt format that includes
    the spec context, constraints, and acceptance criteria in the
    most effective structure for that tool.
    """

    # Prompt format templates for each AI target
    PROMPT_TEMPLATES = {
        "claude": {
            "name": "Claude (Anthropic)",
            "prefix": (
                "You are an expert software developer. I need you to implement "
                "the following specification. Please follow the requirements precisely.\n\n"
            ),
            "structure": (
                "## Project: {name}\n\n"
                "### Description\n{description}\n\n"
                "### Tech Stack\n{tech_stack}\n\n"
                "### Constraints\n{constraints}\n\n"
                "### Specification Sections\n{sections}\n\n"
                "### Acceptance Criteria\n{acceptance_criteria}\n\n"
                "Please implement this step by step, ensuring all acceptance criteria are met. "
                "If anything is unclear, please ask before making assumptions."
            ),
        },
        "cursor": {
            "name": "Cursor",
            "prefix": (
                "@cursor Please implement the following specification in this project.\n\n"
            ),
            "structure": (
                "## Project: {name}\n\n"
                "### Description\n{description}\n\n"
                "### Tech Stack\n{tech_stack}\n\n"
                "### Constraints\n{constraints}\n\n"
                "### Sections\n{sections}\n\n"
                "### Acceptance Criteria\n{acceptance_criteria}\n\n"
                "Implement all sections systematically. Follow the constraints strictly. "
                "Verify each acceptance criterion is satisfied."
            ),
        },
        "copilot": {
            "name": "GitHub Copilot",
            "prefix": (
                "# Implementation Task\n\n"
                "Implement the following specification:\n\n"
            ),
            "structure": (
                "**Project:** {name}\n\n"
                "**Description:** {description}\n\n"
                "**Tech Stack:** {tech_stack}\n\n"
                "**Constraints:**\n{constraints}\n\n"
                "**Requirements:**\n{sections}\n\n"
                "**Acceptance Criteria:**\n{acceptance_criteria}\n\n"
                "Please implement all requirements and ensure all acceptance criteria pass."
            ),
        },
        "windsurf": {
            "name": "Windsurf (Codeium)",
            "prefix": (
                "I need you to build the following project based on this specification.\n\n"
            ),
            "structure": (
                "## Project: {name}\n\n"
                "### Overview\n{description}\n\n"
                "### Technology\n{tech_stack}\n\n"
                "### Rules & Constraints\n{constraints}\n\n"
                "### Detailed Requirements\n{sections}\n\n"
                "### Definition of Done\n{acceptance_criteria}\n\n"
                "Build this project step by step. Follow all constraints. "
                "Make sure every acceptance criterion is fulfilled."
            ),
        },
        "general": {
            "name": "General Purpose",
            "prefix": (
                "Please implement the following software specification:\n\n"
            ),
            "structure": (
                "# {name}\n\n"
                "## Description\n{description}\n\n"
                "## Tech Stack\n{tech_stack}\n\n"
                "## Constraints\n{constraints}\n\n"
                "## Requirements\n{sections}\n\n"
                "## Acceptance Criteria\n{acceptance_criteria}\n\n"
                "Implement all requirements, follow all constraints, and ensure "
                "all acceptance criteria are satisfied."
            ),
        },
    }

    def __init__(self):
        self._targets = list(self.PROMPT_TEMPLATES.keys())

    @property
    def supported_targets(self) -> list:
        """Return list of supported AI target names."""
        return self._targets

    def generate(self, spec: SpecDocument, target: str = "general",
                 include_metadata: bool = True) -> str:
        """
        Generate an AI prompt from a spec document.

        Args:
            spec: The SpecDocument to convert.
            target: AI target name (claude, cursor, copilot, windsurf, general).
            include_metadata: Whether to include version/author metadata.

        Returns:
            A ready-to-paste prompt string.

        Raises:
            ValueError: If the target is not supported.
        """
        target = target.lower().strip()
        template = self.PROMPT_TEMPLATES.get(target)
        if template is None:
            available = ", ".join(self._targets)
            raise ValueError(
                f"Unsupported target '{target}'. Available: {available}"
            )

        # Build formatted sections
        tech_stack = self._format_list(spec.tech_stack)
        constraints = self._format_list(spec.constraints)
        acceptance_criteria = self._format_list(spec.acceptance_criteria, numbered=True)
        sections = self._format_sections(spec.sections)

        # Build the prompt body
        body = template["structure"].format(
            name=spec.name,
            description=spec.description,
            tech_stack=tech_stack,
            constraints=constraints,
            sections=sections,
            acceptance_criteria=acceptance_criteria,
        )

        # Assemble full prompt
        parts = [template["prefix"], body]

        if include_metadata:
            meta = (
                f"\n---\n"
                f"*Spec Version: {spec.version} | "
                f"Author: {spec.author or 'N/A'} | "
                f"Generated by SpecForge-CLI*"
            )
            parts.append(meta)

        return "\n".join(parts)

    def generate_all(self, spec: SpecDocument) -> dict:
        """
        Generate prompts for all supported AI targets.

        Args:
            spec: The SpecDocument to convert.

        Returns:
            A dict mapping target names to prompt strings.
        """
        return {
            target: self.generate(spec, target)
            for target in self._targets
        }

    # --- Internal Helpers -----------------------------------------------------

    @staticmethod
    def _format_list(items: list, numbered: bool = False) -> str:
        """Format a list of strings as bullet points or numbered items."""
        if not items:
            return "(none)"
        if numbered:
            return "\n".join(f"{i + 1}. {item}" for i, item in enumerate(items))
        return "\n".join(f"- {item}" for item in items)

    @staticmethod
    def _format_sections(sections: list) -> str:
        """Format spec sections into a readable prompt structure."""
        if not sections:
            return "(none)"
        lines = []
        for i, section in enumerate(sections, 1):
            priority_label = f" [{section.priority.upper()}]"
            lines.append(f"### {i}. {section.title}{priority_label}")
            lines.append(section.content)
            lines.append("")
        return "\n".join(lines)
