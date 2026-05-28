"""
Interactive TUI wizard for SpecForge-CLI.

Provides a step-by-step terminal wizard for creating specification
documents. Supports default values, validation, and back navigation.
"""

import sys
from typing import Optional, List

from specforge.models import SpecDocument, SpecSection
from specforge.utils import (
    bold, cyan, yellow, green, red, dim,
    print_success, print_error, print_info,
    Messages, now_iso,
)


class InteractiveWizard:
    """
    Interactive terminal wizard for creating SpecDocument instances.

    Guides the user through a multi-step process:
    1. Project name
    2. Description
    3. Tech stack
    4. Sections (add multiple)
    5. Constraints
    6. Acceptance criteria

    Supports 'back' to revisit previous steps and 'quit' to exit.
    """

    TOTAL_STEPS = 6

    def __init__(self):
        self._step = 0
        self._data = {
            "name": "",
            "description": "",
            "tech_stack": [],
            "sections": [],
            "constraints": [],
            "acceptance_criteria": [],
            "author": "",
        }

    def run(self, template_data: Optional[dict] = None) -> Optional[SpecDocument]:
        """
        Run the interactive wizard.

        Args:
            template_data: Optional dict with pre-filled data from a template.
                          Keys: name, description, tech_stack, sections,
                          constraints, acceptance_criteria.

        Returns:
            A SpecDocument if the user completes the wizard, or None if they quit.
        """
        # Pre-fill from template if provided
        if template_data:
            self._data.update({
                "name": template_data.get("name", ""),
                "description": template_data.get("description", ""),
                "tech_stack": list(template_data.get("tech_stack", [])),
                "sections": [],
                "constraints": list(template_data.get("constraints", [])),
                "acceptance_criteria": list(template_data.get("acceptance_criteria", [])),
            })
            # Convert template section dicts to SpecSection objects
            for s in template_data.get("sections", []):
                if isinstance(s, dict):
                    self._data["sections"].append(SpecSection.from_dict(s))
                elif isinstance(s, SpecSection):
                    self._data["sections"].append(s)

        print()
        print_info(Messages.get("enter_project_name"))
        print(f"  {dim(Messages.get('back'))}")
        print()

        steps = [
            self._step_name,
            self._step_description,
            self._step_tech_stack,
            self._step_sections,
            self._step_constraints,
            self._step_acceptance_criteria,
        ]

        self._step = 0
        while self._step < len(steps):
            step_fn = steps[self._step]
            result = step_fn()
            if result == "quit":
                print()
                print_info("Wizard cancelled.")
                return None
            elif result == "back":
                if self._step > 0:
                    self._step -= 1
                else:
                    print()
                    print_info("Already at the first step.")
            else:
                self._step += 1

        # Build the final document
        doc = SpecDocument(
            name=self._data["name"],
            description=self._data["description"],
            tech_stack=self._data["tech_stack"],
            sections=self._data["sections"],
            constraints=self._data["constraints"],
            acceptance_criteria=self._data["acceptance_criteria"],
            author=self._data["author"],
        )
        return doc

    # --- Step Functions -------------------------------------------------------

    def _step_name(self) -> str:
        """Step 1: Get project name."""
        self._print_step_header(1)
        default = self._data["name"]
        prompt = f"  {cyan('>')} Project name"
        if default:
            prompt += f" {dim(f'[default: {default}]')}"
        prompt += ": "

        value = input(prompt).strip()
        if value == "quit":
            return "quit"
        if value == "back":
            return "back"
        if value:
            self._data["name"] = value
        elif not default:
            print()
            print_error("Project name is required.")
            return "back"  # Stay on same step
        return "next"

    def _step_description(self) -> str:
        """Step 2: Get project description."""
        self._print_step_header(2)
        default = self._data["description"]
        prompt = f"  {cyan('>')} Project description"
        if default:
            prompt += f" {dim(f'[default: {default[:50]}...]')}"
        prompt += ":\n  "

        value = input(prompt).strip()
        if value == "quit":
            return "quit"
        if value == "back":
            return "back"
        if value:
            self._data["description"] = value
        elif not default:
            print()
            print_error("Description is required (min 10 characters).")
            return "back"
        return "next"

    def _step_tech_stack(self) -> str:
        """Step 3: Get tech stack."""
        self._print_step_header(3)
        current = self._data["tech_stack"]
        if current:
            print(f"  {dim('Current: ' + ', '.join(current))}")
            print(f"  {dim('(Enter to keep current, or type new values)')}")

        prompt = f"  {cyan('>')} Tech stack (comma-separated): "
        value = input(prompt).strip()
        if value == "quit":
            return "quit"
        if value == "back":
            return "back"
        if value:
            self._data["tech_stack"] = [
                t.strip() for t in value.split(",") if t.strip()
            ]
        return "next"

    def _step_sections(self) -> str:
        """Step 4: Add/edit sections."""
        self._print_step_header(4)

        # Show existing sections
        if self._data["sections"]:
            print()
            for i, section in enumerate(self._data["sections"], 1):
                priority_color = {
                    "high": red, "medium": yellow, "low": green,
                }.get(section.priority, lambda x: x)
                status_color = {
                    "draft": dim, "review": cyan, "approved": green,
                }.get(section.status, lambda x: x)
                print(
                    f"    {i}. {bold(section.title)} "
                    f"{priority_color(f'[{section.priority}]')} "
                    f"{status_color(f'[{section.status}]')}"
                )
            print()

        print(f"  {dim('Commands: add, edit N, remove N, done, back, quit')}")
        print()

        while True:
            prompt = f"  {cyan('>')} Section action: "
            action = input(prompt).strip().lower()

            if action == "quit":
                return "quit"
            elif action == "back":
                return "back"
            elif action == "done":
                if not self._data["sections"]:
                    print()
                    print_error("Add at least one section before continuing.")
                    continue
                return "next"
            elif action == "add":
                section = self._add_section()
                if section:
                    self._data["sections"].append(section)
            elif action.startswith("edit "):
                try:
                    idx = int(action.split()[1]) - 1
                    self._edit_section(idx)
                except (ValueError, IndexError):
                    print_error("Invalid section number.")
            elif action.startswith("remove "):
                try:
                    idx = int(action.split()[1]) - 1
                    if 0 <= idx < len(self._data["sections"]):
                        removed = self._data["sections"].pop(idx)
                        print_info(f"Removed section: {removed.title}")
                    else:
                        print_error("Invalid section number.")
                except (ValueError, IndexError):
                    print_error("Invalid section number.")
            elif action == "":
                continue
            else:
                print_error(f"Unknown action: {action}")

    def _step_constraints(self) -> str:
        """Step 5: Get constraints."""
        self._print_step_header(5)
        current = self._data["constraints"]
        if current:
            print(f"  {dim('Current constraints:')}")
            for c in current:
                print(f"    - {c}")
            print(f"  {dim('(Enter to keep current, or type new ones)')}")

        print(f"  {cyan('>')} Constraints (one per line, empty line to finish):")
        constraints = []
        while True:
            prompt = f"    {dim(f'{len(constraints) + 1}.')} "
            value = input(prompt).strip()
            if value == "quit":
                return "quit"
            if value == "back":
                return "back"
            if value == "":
                break
            constraints.append(value)

        if constraints:
            self._data["constraints"] = constraints
        elif not current:
            print_info("No constraints defined (you can add them later).")

        return "next"

    def _step_acceptance_criteria(self) -> str:
        """Step 6: Get acceptance criteria."""
        self._print_step_header(6)
        current = self._data["acceptance_criteria"]
        if current:
            print(f"  {dim('Current acceptance criteria:')}")
            for c in current:
                print(f"    - {c}")
            print(f"  {dim('(Enter to keep current, or type new ones)')}")

        print(f"  {cyan('>')} Acceptance criteria (one per line, empty line to finish):")
        criteria = []
        while True:
            prompt = f"    {dim(f'{len(criteria) + 1}.')} "
            value = input(prompt).strip()
            if value == "quit":
                return "quit"
            if value == "back":
                return "back"
            if value == "":
                break
            criteria.append(value)

        if criteria:
            self._data["acceptance_criteria"] = criteria
        elif not current:
            print_info("No acceptance criteria defined (you can add them later).")

        return "next"

    # --- Section Sub-wizard ---------------------------------------------------

    def _add_section(self) -> Optional[SpecSection]:
        """Interactive sub-wizard to add a new section."""
        print()
        print(f"  {bold('--- Add New Section ---')}")

        # Title
        title = input(f"  {cyan('>')} Title: ").strip()
        if not title or title == "quit":
            return None

        # Content
        print(f"  {cyan('>')} Content (type your content, empty line to finish):")
        content_lines = []
        while True:
            line = input(f"    ")
            if line.strip() == "":
                if content_lines:
                    break
                continue
            content_lines.append(line)
        content = "\n".join(content_lines)

        # Priority
        priority = "medium"
        while True:
            value = input(
                f"  {cyan('>')} Priority {dim('[high/medium/low, default: medium]')}: "
            ).strip().lower()
            if value in ("high", "medium", "low"):
                priority = value
                break
            elif value == "":
                break
            else:
                print_error(Messages.get("invalid_priority"))

        section = SpecSection(
            title=title,
            content=content,
            priority=priority,
            status="draft",
        )
        print_success(f"Section '{title}' added.")
        return section

    def _edit_section(self, index: int):
        """Edit an existing section."""
        if index < 0 or index >= len(self._data["sections"]):
            print_error("Invalid section number.")
            return

        section = self._data["sections"][index]
        print()
        print(f"  {bold(f'--- Editing: {section.title} ---')}")
        print(f"  {dim('Leave blank to keep current value.')}")

        # Title
        new_title = input(f"  {cyan('>')} Title {dim(f'[{section.title}]')}: ").strip()
        if new_title:
            section.title = new_title

        # Content
        print(f"  {cyan('>')} Content {dim('(type new content, empty line to keep current)')}:")
        content_lines = []
        while True:
            line = input(f"    ")
            if line.strip() == "":
                if content_lines:
                    break
                continue
            content_lines.append(line)
        if content_lines:
            section.content = "\n".join(content_lines)

        # Priority
        new_priority = input(
            f"  {cyan('>')} Priority {dim(f'[{section.priority}]')}: "
        ).strip().lower()
        if new_priority in ("high", "medium", "low"):
            section.priority = new_priority

        print_success(f"Section '{section.title}' updated.")

    # --- UI Helpers -----------------------------------------------------------

    def _print_step_header(self, step_num: int):
        """Print a step header with progress indicator."""
        print()
        step_text = Messages.get("step", current=step_num, total=self.TOTAL_STEPS)
        print(f"  {bold(cyan(f'[{step_text}]'))}")
        print(f"  {'─' * 40}")
