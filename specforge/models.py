"""
Data models for SpecForge-CLI.

Defines the core data structures: SpecDocument, SpecSection, and SpecChange.
All models support serialization to/from dict, JSON, and YAML-like formats.
Uses only Python standard library (dataclasses, json).
"""

import json
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import List, Optional, Dict, Any

from specforge.utils import now_iso


@dataclass
class SpecSection:
    """A single section within a specification document."""

    title: str = ""
    content: str = ""
    priority: str = "medium"  # high, medium, low
    status: str = "draft"     # draft, review, approved

    # --- Validation -----------------------------------------------------------

    VALID_PRIORITIES = ("high", "medium", "low")
    VALID_STATUSES = ("draft", "review", "approved")

    def __post_init__(self):
        """Normalize priority and status to lowercase."""
        self.priority = self.priority.lower()
        self.status = self.status.lower()

    def is_valid(self) -> bool:
        """Check if this section has valid field values."""
        return (
            bool(self.title.strip())
            and self.priority in self.VALID_PRIORITIES
            and self.status in self.VALID_STATUSES
        )

    # --- Serialization ---------------------------------------------------------

    def to_dict(self) -> Dict[str, Any]:
        """Convert to a plain dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SpecSection":
        """Create a SpecSection from a dictionary."""
        return cls(
            title=data.get("title", ""),
            content=data.get("content", ""),
            priority=data.get("priority", "medium"),
            status=data.get("status", "draft"),
        )

    def to_json(self, indent: int = 2) -> str:
        """Serialize to a JSON string."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    def to_yaml(self, indent: int = 2) -> str:
        """Serialize to a simple YAML-like string (not full YAML spec)."""
        prefix = " " * indent
        lines = [
            f"title: \"{self.title}\"",
            f"{prefix}content: |",
        ]
        if self.content.strip():
            for content_line in self.content.strip().split("\n"):
                lines.append(f"{prefix}  {content_line}")
        else:
            lines.append(f"{prefix}  ")
        lines.extend([
            f"{prefix}priority: {self.priority}",
            f"{prefix}status: {self.status}",
        ])
        return "\n".join(lines)


@dataclass
class SpecDocument:
    """
    A complete specification document.

    Attributes:
        name: Project or feature name.
        version: Spec version string (e.g. "1.0.0").
        description: High-level description of what is being specified.
        author: Author name or identifier.
        created_at: ISO 8601 creation timestamp.
        updated_at: ISO 8601 last-update timestamp.
        sections: Ordered list of SpecSection objects.
        tech_stack: List of technology names.
        constraints: List of constraint strings.
        acceptance_criteria: List of acceptance criteria strings.
    """

    name: str = ""
    version: str = "1.0.0"
    description: str = ""
    author: str = ""
    created_at: str = field(default_factory=now_iso)
    updated_at: str = field(default_factory=now_iso)
    sections: List[SpecSection] = field(default_factory=list)
    tech_stack: List[str] = field(default_factory=list)
    constraints: List[str] = field(default_factory=list)
    acceptance_criteria: List[str] = field(default_factory=list)

    def touch(self):
        """Update the updated_at timestamp to now."""
        self.updated_at = now_iso()

    def add_section(self, section: SpecSection):
        """Add a section and update the timestamp."""
        self.sections.append(section)
        self.touch()

    def remove_section(self, index: int):
        """Remove a section by index and update the timestamp."""
        if 0 <= index < len(self.sections):
            self.sections.pop(index)
            self.touch()

    def find_section(self, title: str) -> Optional[SpecSection]:
        """Find a section by title (case-insensitive)."""
        for section in self.sections:
            if section.title.lower() == title.lower():
                return section
        return None

    # --- Serialization ---------------------------------------------------------

    def to_dict(self) -> Dict[str, Any]:
        """Convert to a plain dictionary, with sections as list of dicts."""
        data = asdict(self)
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SpecDocument":
        """Create a SpecDocument from a dictionary."""
        sections = [
            SpecSection.from_dict(s) if isinstance(s, dict) else s
            for s in data.get("sections", [])
        ]
        return cls(
            name=data.get("name", ""),
            version=data.get("version", "1.0.0"),
            description=data.get("description", ""),
            author=data.get("author", ""),
            created_at=data.get("created_at", now_iso()),
            updated_at=data.get("updated_at", now_iso()),
            sections=sections,
            tech_stack=data.get("tech_stack", []),
            constraints=data.get("constraints", []),
            acceptance_criteria=data.get("acceptance_criteria", []),
        )

    def to_json(self, indent: int = 2) -> str:
        """Serialize to a JSON string."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str: str) -> "SpecDocument":
        """Deserialize from a JSON string."""
        data = json.loads(json_str)
        return cls.from_dict(data)

    def to_yaml(self) -> str:
        """Serialize to a simple YAML-like string."""
        lines = [
            f"# SpecForge Specification",
            f"name: \"{self.name}\"",
            f"version: \"{self.version}\"",
            f"description: \"{self.description}\"",
            f"author: \"{self.author}\"",
            f"created_at: \"{self.created_at}\"",
            f"updated_at: \"{self.updated_at}\"",
            "",
            "tech_stack:",
        ]
        for tech in self.tech_stack:
            lines.append(f"  - {tech}")

        lines.append("")
        lines.append("constraints:")
        for constraint in self.constraints:
            lines.append(f"  - \"{constraint}\"")

        lines.append("")
        lines.append("acceptance_criteria:")
        for criterion in self.acceptance_criteria:
            lines.append(f"  - \"{criterion}\"")

        lines.append("")
        lines.append("sections:")
        for i, section in enumerate(self.sections):
            lines.append(f"  - #{i + 1} {section.title}")
            for yaml_line in section.to_yaml(indent=4).split("\n"):
                lines.append(f"    {yaml_line}")
            lines.append("")

        return "\n".join(lines)


@dataclass
class SpecChange:
    """
    Represents a single change between two spec versions.

    Attributes:
        change_type: One of 'added', 'removed', 'modified'.
        section_title: Title of the affected section.
        field: The specific field that changed (for 'modified' type).
        old_value: Previous value (for 'modified' type).
        new_value: New value (for 'modified' type).
        timestamp: When this change was detected.
    """

    change_type: str = "modified"  # added, removed, modified
    section_title: str = ""
    field_name: str = ""
    old_value: str = ""
    new_value: str = ""
    timestamp: str = field(default_factory=now_iso)

    VALID_TYPES = ("added", "removed", "modified")

    def __post_init__(self):
        self.change_type = self.change_type.lower()

    def to_dict(self) -> Dict[str, Any]:
        """Convert to a plain dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SpecChange":
        """Create a SpecChange from a dictionary."""
        return cls(
            change_type=data.get("change_type", "modified"),
            section_title=data.get("section_title", ""),
            field_name=data.get("field_name", data.get("field", "")),
            old_value=data.get("old_value", ""),
            new_value=data.get("new_value", ""),
            timestamp=data.get("timestamp", now_iso()),
        )

    def to_json(self, indent: int = 2) -> str:
        """Serialize to a JSON string."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    def to_yaml(self) -> str:
        """Serialize to a simple YAML-like string."""
        return "\n".join([
            f"- change_type: {self.change_type}",
            f"  section_title: \"{self.section_title}\"",
            f"  field: \"{self.field_name}\"",
            f"  old_value: \"{self.old_value}\"",
            f"  new_value: \"{self.new_value}\"",
            f"  timestamp: \"{self.timestamp}\"",
        ])
