"""
Specification validation engine for SpecForge-CLI.

Provides a rule-based validation system that checks spec documents
for completeness, consistency, and quality.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

from specforge.models import SpecDocument, SpecSection
from specforge.utils import Messages


@dataclass
class ValidationIssue:
    """A single validation finding."""

    severity: str = "info"  # error, warning, info
    field: str = ""
    message: str = ""
    suggestion: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "severity": self.severity,
            "field": self.field,
            "message": self.message,
            "suggestion": self.suggestion,
        }


@dataclass
class ValidationReport:
    """Complete validation report with all issues."""

    issues: List[ValidationIssue] = field(default_factory=list)
    is_valid: bool = True

    @property
    def errors(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == "error"]

    @property
    def warnings(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == "warning"]

    @property
    def infos(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == "info"]

    def add(self, severity: str, field: str, message: str, suggestion: str = ""):
        """Add a validation issue."""
        self.issues.append(ValidationIssue(
            severity=severity,
            field=field,
            message=message,
            suggestion=suggestion,
        ))
        if severity == "error":
            self.is_valid = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "is_valid": self.is_valid,
            "error_count": len(self.errors),
            "warning_count": len(self.warnings),
            "info_count": len(self.infos),
            "issues": [i.to_dict() for i in self.issues],
        }


class SpecValidator:
    """
    Validates SpecDocument instances against a set of rules.

    Rules check for required fields, section completeness,
    constraint formatting, and SMART acceptance criteria.
    """

    def __init__(self):
        self._rules = [
            self._check_name,
            self._check_description,
            self._check_sections_exist,
            self._check_section_titles,
            self._check_section_content,
            self._check_tech_stack,
            self._check_constraints,
            self._check_acceptance_criteria,
            self._check_version,
            self._check_author,
        ]

    def validate(self, spec: SpecDocument) -> ValidationReport:
        """
        Run all validation rules against a spec document.

        Args:
            spec: The SpecDocument to validate.

        Returns:
            A ValidationReport with all findings.
        """
        report = ValidationReport()
        for rule in self._rules:
            rule(spec, report)
        return report

    # --- Individual Rules -----------------------------------------------------

    def _check_name(self, spec: SpecDocument, report: ValidationReport):
        """Name must be non-empty."""
        if not spec.name or not spec.name.strip():
            report.add(
                severity="error",
                field="name",
                message="Project name is required.",
                suggestion="Provide a descriptive project name.",
            )
        elif len(spec.name.strip()) < 2:
            report.add(
                severity="warning",
                field="name",
                message="Project name is very short.",
                suggestion="Consider using a more descriptive name.",
            )

    def _check_description(self, spec: SpecDocument, report: ValidationReport):
        """Description must be at least 10 characters."""
        if not spec.description or not spec.description.strip():
            report.add(
                severity="error",
                field="description",
                message="Project description is required.",
                suggestion="Provide a description of at least 10 characters.",
            )
        elif len(spec.description.strip()) < 10:
            report.add(
                severity="warning",
                field="description",
                message="Description is too short (minimum 10 characters).",
                suggestion="Expand the description to better explain the project.",
            )

    def _check_sections_exist(self, spec: SpecDocument, report: ValidationReport):
        """At least one section is required."""
        if not spec.sections:
            report.add(
                severity="error",
                field="sections",
                message="At least one section is required.",
                suggestion="Add sections to describe different aspects of the specification.",
            )
        elif len(spec.sections) < 3:
            report.add(
                severity="warning",
                field="sections",
                message="Consider adding more sections for a comprehensive spec.",
                suggestion="A good spec typically has 5-10 sections covering different areas.",
            )

    def _check_section_titles(self, spec: SpecDocument, report: ValidationReport):
        """All sections must have non-empty titles."""
        titles_seen = set()
        for i, section in enumerate(spec.sections):
            if not section.title or not section.title.strip():
                report.add(
                    severity="error",
                    field=f"sections[{i}].title",
                    message=f"Section {i + 1} has no title.",
                    suggestion="Give every section a descriptive title.",
                )
            else:
                title_lower = section.title.strip().lower()
                if title_lower in titles_seen:
                    report.add(
                        severity="warning",
                        field=f"sections[{i}].title",
                        message=f"Duplicate section title: '{section.title}'.",
                        suggestion="Use unique titles for each section.",
                    )
                titles_seen.add(title_lower)

    def _check_section_content(self, spec: SpecDocument, report: ValidationReport):
        """Sections should have meaningful content."""
        for i, section in enumerate(spec.sections):
            if not section.content or not section.content.strip():
                report.add(
                    severity="warning",
                    field=f"sections[{i}].content",
                    message=f"Section '{section.title}' has no content.",
                    suggestion="Add detailed content to this section.",
                )
            elif len(section.content.strip()) < 20:
                report.add(
                    severity="info",
                    field=f"sections[{i}].content",
                    message=f"Section '{section.title}' has very little content.",
                    suggestion="Consider expanding this section for better clarity.",
                )

    def _check_tech_stack(self, spec: SpecDocument, report: ValidationReport):
        """Tech stack is recommended but not required."""
        if not spec.tech_stack:
            report.add(
                severity="warning",
                field="tech_stack",
                message="No tech stack specified.",
                suggestion="List the technologies, frameworks, and tools to be used.",
            )

    def _check_constraints(self, spec: SpecDocument, report: ValidationReport):
        """Constraints are recommended."""
        if not spec.constraints:
            report.add(
                severity="warning",
                field="constraints",
                message="No constraints defined.",
                suggestion="Define constraints and limitations to guide development.",
            )
        else:
            for i, constraint in enumerate(spec.constraints):
                if len(constraint.strip()) < 5:
                    report.add(
                        severity="info",
                        field=f"constraints[{i}]",
                        message=f"Constraint {i + 1} is very short.",
                        suggestion="Make constraints specific and actionable.",
                    )

    def _check_acceptance_criteria(self, spec: SpecDocument, report: ValidationReport):
        """
        Check acceptance criteria for SMART qualities.
        SMART: Specific, Measurable, Achievable, Relevant, Time-bound.
        """
        if not spec.acceptance_criteria:
            report.add(
                severity="warning",
                field="acceptance_criteria",
                message="No acceptance criteria defined.",
                suggestion="Define clear acceptance criteria to know when the project is complete.",
            )
        else:
            for i, criterion in enumerate(spec.acceptance_criteria):
                text = criterion.strip()
                if len(text) < 10:
                    report.add(
                        severity="info",
                        field=f"acceptance_criteria[{i}]",
                        message=f"Acceptance criterion {i + 1} is very short.",
                        suggestion="Make acceptance criteria specific and testable.",
                    )
                # Check for measurability indicators
                measurable_keywords = (
                    "must", "should", "shall", "will", ">= ", "<= ",
                    "percent", "%", "within", "response time", "coverage",
                )
                if not any(kw in text.lower() for kw in measurable_keywords):
                    report.add(
                        severity="info",
                        field=f"acceptance_criteria[{i}]",
                        message=f"Acceptance criterion '{text[:50]}...' may not be measurable.",
                        suggestion="Use measurable language (e.g., 'must', 'should', specific metrics).",
                    )

    def _check_version(self, spec: SpecDocument, report: ValidationReport):
        """Version should follow semantic versioning."""
        if not spec.version or not spec.version.strip():
            report.add(
                severity="info",
                field="version",
                message="No version specified.",
                suggestion="Set a version following semantic versioning (e.g., 1.0.0).",
            )

    def _check_author(self, spec: SpecDocument, report: ValidationReport):
        """Author is recommended."""
        if not spec.author or not spec.author.strip():
            report.add(
                severity="info",
                field="author",
                message="No author specified.",
                suggestion="Add the author name for attribution.",
            )
