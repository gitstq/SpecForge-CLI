"""
Spec diff tracker for SpecForge-CLI.

Compares two spec versions and generates structured diff reports
with added, removed, and modified sections. Maintains a change
history in .specforge/history.json.
"""

import json
import os
from typing import List, Dict, Any, Optional, Tuple

from specforge.models import SpecDocument, SpecSection, SpecChange
from specforge.utils import (
    read_json, write_json, now_iso,
    SPECFORGE_HISTORY, print_info, print_success,
    green, red, yellow, cyan, bold, dim,
)


class SpecDiffer:
    """
    Compares two SpecDocument instances and tracks changes over time.

    Generates colored terminal diffs and maintains a history log
    in the .specforge directory.
    """

    def __init__(self, history_path: Optional[str] = None):
        """
        Initialize the differ.

        Args:
            history_path: Path to the history JSON file.
                          Defaults to .specforge/history.json.
        """
        self.history_path = history_path or SPECFORGE_HISTORY

    # --- Public API -----------------------------------------------------------

    def diff(self, old_spec: SpecDocument, new_spec: SpecDocument) -> List[SpecChange]:
        """
        Compare two spec versions and return a list of changes.

        Args:
            old_spec: The previous version of the spec.
            new_spec: The new version of the spec.

        Returns:
            A list of SpecChange objects describing the differences.
        """
        changes = []

        # Compare metadata
        if old_spec.name != new_spec.name:
            changes.append(SpecChange(
                change_type="modified",
                section_title="[metadata]",
                field_name="name",
                old_value=old_spec.name,
                new_value=new_spec.name,
            ))

        if old_spec.description != new_spec.description:
            changes.append(SpecChange(
                change_type="modified",
                section_title="[metadata]",
                field_name="description",
                old_value=old_spec.description[:100] + ("..." if len(old_spec.description) > 100 else ""),
                new_value=new_spec.description[:100] + ("..." if len(new_spec.description) > 100 else ""),
            ))

        if old_spec.version != new_spec.version:
            changes.append(SpecChange(
                change_type="modified",
                section_title="[metadata]",
                field_name="version",
                old_value=old_spec.version,
                new_value=new_spec.version,
            ))

        # Compare tech stack
        old_stack = set(old_spec.tech_stack)
        new_stack = set(new_spec.tech_stack)
        for tech in new_stack - old_stack:
            changes.append(SpecChange(
                change_type="added",
                section_title="[tech_stack]",
                field_name="tech",
                old_value="",
                new_value=tech,
            ))
        for tech in old_stack - new_stack:
            changes.append(SpecChange(
                change_type="removed",
                section_title="[tech_stack]",
                field_name="tech",
                old_value=tech,
                new_value="",
            ))

        # Compare constraints
        old_constraints = set(old_spec.constraints)
        new_constraints = set(new_spec.constraints)
        for c in new_constraints - old_constraints:
            changes.append(SpecChange(
                change_type="added",
                section_title="[constraints]",
                field_name="constraint",
                old_value="",
                new_value=c,
            ))
        for c in old_constraints - new_constraints:
            changes.append(SpecChange(
                change_type="removed",
                section_title="[constraints]",
                field_name="constraint",
                old_value=c,
                new_value="",
            ))

        # Compare acceptance criteria
        old_ac = set(old_spec.acceptance_criteria)
        new_ac = set(new_spec.acceptance_criteria)
        for c in new_ac - old_ac:
            changes.append(SpecChange(
                change_type="added",
                section_title="[acceptance_criteria]",
                field_name="criterion",
                old_value="",
                new_value=c,
            ))
        for c in old_ac - new_ac:
            changes.append(SpecChange(
                change_type="removed",
                section_title="[acceptance_criteria]",
                field_name="criterion",
                old_value=c,
                new_value="",
            ))

        # Compare sections
        old_section_map = {s.title.lower(): s for s in old_spec.sections}
        new_section_map = {s.title.lower(): s for s in new_spec.sections}

        old_titles = set(old_section_map.keys())
        new_titles = set(new_section_map.keys())

        # Added sections
        for title in sorted(new_titles - old_titles):
            section = new_section_map[title]
            changes.append(SpecChange(
                change_type="added",
                section_title=section.title,
                field_name="section",
                old_value="",
                new_value=section.content[:100] + ("..." if len(section.content) > 100 else ""),
            ))

        # Removed sections
        for title in sorted(old_titles - new_titles):
            section = old_section_map[title]
            changes.append(SpecChange(
                change_type="removed",
                section_title=section.title,
                field_name="section",
                old_value=section.content[:100] + ("..." if len(section.content) > 100 else ""),
                new_value="",
            ))

        # Modified sections
        for title in sorted(old_titles & new_titles):
            old_section = old_section_map[title]
            new_section = new_section_map[title]

            if old_section.content != new_section.content:
                changes.append(SpecChange(
                    change_type="modified",
                    section_title=old_section.title,
                    field_name="content",
                    old_value=old_section.content[:100] + ("..." if len(old_section.content) > 100 else ""),
                    new_value=new_section.content[:100] + ("..." if len(new_section.content) > 100 else ""),
                ))

            if old_section.priority != new_section.priority:
                changes.append(SpecChange(
                    change_type="modified",
                    section_title=old_section.title,
                    field_name="priority",
                    old_value=old_section.priority,
                    new_value=new_section.priority,
                ))

            if old_section.status != new_section.status:
                changes.append(SpecChange(
                    change_type="modified",
                    section_title=old_section.title,
                    field_name="status",
                    old_value=old_section.status,
                    new_value=new_section.status,
                ))

        return changes

    def diff_files(self, file_a: str, file_b: str) -> List[SpecChange]:
        """
        Compare two spec files and return changes.

        Args:
            file_a: Path to the old spec file.
            file_b: Path to the new spec file.

        Returns:
            A list of SpecChange objects.

        Raises:
            FileNotFoundError: If either file does not exist.
            ValueError: If either file is not a valid spec.
        """
        spec_a = self._load_spec(file_a)
        spec_b = self._load_spec(file_b)
        return self.diff(spec_a, spec_b)

    def print_diff(self, changes: List[SpecChange]):
        """
        Print a colored diff report to the terminal.

        Args:
            changes: List of SpecChange objects to display.
        """
        if not changes:
            print_info("No differences found.")
            return

        added = [c for c in changes if c.change_type == "added"]
        removed = [c for c in changes if c.change_type == "removed"]
        modified = [c for c in changes if c.change_type == "modified"]

        print()
        if added:
            print(f"  {green(bold(f'+ Added ({len(added)}):'))}")
            for c in added:
                print(f"    {green('+')} {bold(c.section_title)}: {c.new_value}")
            print()

        if removed:
            print(f"  {red(bold(f'- Removed ({len(removed)}):'))}")
            for c in removed:
                print(f"    {red('-')} {bold(c.section_title)}: {c.old_value}")
            print()

        if modified:
            print(f"  {yellow(bold(f'~ Modified ({len(modified)}):'))}")
            for c in modified:
                print(f"    {yellow('~')} {bold(c.section_title)}.{c.field_name}")
                if c.old_value:
                    print(f"      {red(f'- {c.old_value}')}")
                if c.new_value:
                    print(f"      {green(f'+ {c.new_value}')}")
            print()

        print(f"  {dim(f'Total: {len(changes)} change(s)')}")
        print()

    def save_history(self, spec_name: str, changes: List[SpecChange],
                     old_version: str = "", new_version: str = ""):
        """
        Append a diff record to the history file.

        Args:
            spec_name: Name of the spec that was changed.
            changes: List of SpecChange objects.
            old_version: Version string of the old spec.
            new_version: Version string of the new spec.
        """
        history = self._load_history()

        record = {
            "spec_name": spec_name,
            "timestamp": now_iso(),
            "old_version": old_version,
            "new_version": new_version,
            "change_count": len(changes),
            "changes": [c.to_dict() for c in changes],
        }

        history.append(record)
        write_json(self.history_path, history)

    def get_history(self, spec_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get the change history, optionally filtered by spec name.

        Args:
            spec_name: If provided, only return records for this spec.

        Returns:
            A list of history records.
        """
        history = self._load_history()
        if spec_name:
            history = [h for h in history if h.get("spec_name") == spec_name]
        return history

    # --- Internal Helpers -----------------------------------------------------

    @staticmethod
    def _load_spec(filepath: str) -> SpecDocument:
        """Load a SpecDocument from a JSON file."""
        data = read_json(filepath)
        if data is None:
            raise FileNotFoundError(f"Cannot read spec file: {filepath}")
        return SpecDocument.from_dict(data)

    def _load_history(self) -> List[Dict[str, Any]]:
        """Load the history JSON file, or return an empty list."""
        data = read_json(self.history_path)
        if data is None:
            return []
        if not isinstance(data, list):
            return []
        return data
