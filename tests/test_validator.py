"""
Unit tests for SpecForge-CLI validation engine.

Tests SpecValidator with various spec documents including
valid, invalid, and edge-case scenarios.
"""

import unittest

from specforge.models import SpecDocument, SpecSection
from specforge.validator import SpecValidator, ValidationReport


class TestSpecValidator(unittest.TestCase):
    """Tests for the SpecValidator class."""

    def setUp(self):
        """Set up a validator instance for testing."""
        self.validator = SpecValidator()

    def _make_valid_doc(self) -> SpecDocument:
        """Create a valid spec document for testing."""
        return SpecDocument(
            name="Test Project",
            version="1.0.0",
            description="A comprehensive test project with enough description length.",
            author="testuser",
            sections=[
                SpecSection(
                    title="Overview",
                    content="This is the project overview with sufficient content for validation.",
                    priority="high",
                    status="draft",
                ),
                SpecSection(
                    title="API Design",
                    content="Detailed API design with endpoints and schemas described thoroughly.",
                    priority="high",
                    status="draft",
                ),
                SpecSection(
                    title="Testing",
                    content="Testing strategy and coverage requirements for the project.",
                    priority="medium",
                    status="draft",
                ),
                SpecSection(
                    title="Deployment",
                    content="Deployment instructions and CI/CD pipeline configuration.",
                    priority="low",
                    status="draft",
                ),
                SpecSection(
                    title="Security",
                    content="Security considerations and authentication mechanisms.",
                    priority="medium",
                    status="draft",
                ),
            ],
            tech_stack=["Python", "FastAPI", "PostgreSQL"],
            constraints=[
                "Must follow RESTful design principles",
                "All endpoints must have authentication",
            ],
            acceptance_criteria=[
                "All endpoints must return correct HTTP status codes",
                "Test coverage must be >= 80%",
            ],
        )

    def test_valid_spec_passes(self):
        """Test that a well-formed spec passes validation."""
        doc = self._make_valid_doc()
        report = self.validator.validate(doc)
        self.assertTrue(report.is_valid)
        self.assertEqual(len(report.errors), 0)

    def test_empty_name_fails(self):
        """Test that an empty name produces an error."""
        doc = self._make_valid_doc()
        doc.name = ""
        report = self.validator.validate(doc)
        self.assertFalse(report.is_valid)
        self.assertTrue(any(i.field == "name" and i.severity == "error" for i in report.issues))

    def test_short_name_warning(self):
        """Test that a very short name produces a warning."""
        doc = self._make_valid_doc()
        doc.name = "A"
        report = self.validator.validate(doc)
        # Should have a warning for short name
        self.assertTrue(any(
            i.field == "name" and i.severity == "warning"
            for i in report.issues
        ))

    def test_empty_description_fails(self):
        """Test that an empty description produces an error."""
        doc = self._make_valid_doc()
        doc.description = ""
        report = self.validator.validate(doc)
        self.assertFalse(report.is_valid)
        self.assertTrue(any(i.field == "description" and i.severity == "error" for i in report.issues))

    def test_short_description_warning(self):
        """Test that a short description produces a warning."""
        doc = self._make_valid_doc()
        doc.description = "Short"
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.field == "description" and i.severity == "warning"
            for i in report.issues
        ))

    def test_no_sections_fails(self):
        """Test that no sections produces an error."""
        doc = self._make_valid_doc()
        doc.sections = []
        report = self.validator.validate(doc)
        self.assertFalse(report.is_valid)
        self.assertTrue(any(i.field == "sections" and i.severity == "error" for i in report.issues))

    def test_few_sections_warning(self):
        """Test that very few sections produces a warning."""
        doc = self._make_valid_doc()
        doc.sections = [SpecSection(title="Only One", content="Content")]
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.field == "sections" and i.severity == "warning"
            for i in report.issues
        ))

    def test_empty_section_title_fails(self):
        """Test that a section with empty title produces an error."""
        doc = self._make_valid_doc()
        doc.sections[0].title = ""
        report = self.validator.validate(doc)
        self.assertFalse(report.is_valid)
        self.assertTrue(any(
            i.severity == "error" and "title" in i.field
            for i in report.issues
        ))

    def test_duplicate_section_titles_warning(self):
        """Test that duplicate section titles produce a warning."""
        doc = self._make_valid_doc()
        doc.sections[1].title = "Overview"  # Duplicate
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.severity == "warning" and "Duplicate" in i.message
            for i in report.issues
        ))

    def test_empty_section_content_warning(self):
        """Test that empty section content produces a warning."""
        doc = self._make_valid_doc()
        doc.sections[0].content = ""
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.severity == "warning" and "content" in i.field
            for i in report.issues
        ))

    def test_short_section_content_info(self):
        """Test that very short section content produces an info."""
        doc = self._make_valid_doc()
        doc.sections[0].content = "Too short"
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.severity == "info" and "content" in i.field
            for i in report.issues
        ))

    def test_no_tech_stack_warning(self):
        """Test that missing tech stack produces a warning."""
        doc = self._make_valid_doc()
        doc.tech_stack = []
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.field == "tech_stack" and i.severity == "warning"
            for i in report.issues
        ))

    def test_no_constraints_warning(self):
        """Test that missing constraints produces a warning."""
        doc = self._make_valid_doc()
        doc.constraints = []
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.field == "constraints" and i.severity == "warning"
            for i in report.issues
        ))

    def test_short_constraint_info(self):
        """Test that a very short constraint produces an info."""
        doc = self._make_valid_doc()
        doc.constraints = ["tiny"]
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.severity == "info" and "constraint" in i.field
            for i in report.issues
        ))

    def test_no_acceptance_criteria_warning(self):
        """Test that missing acceptance criteria produces a warning."""
        doc = self._make_valid_doc()
        doc.acceptance_criteria = []
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.field == "acceptance_criteria" and i.severity == "warning"
            for i in report.issues
        ))

    def test_non_measurable_criteria_info(self):
        """Test that non-measurable acceptance criteria produce an info."""
        doc = self._make_valid_doc()
        doc.acceptance_criteria = ["It works well"]
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.severity == "info" and "measurable" in i.message.lower()
            for i in report.issues
        ))

    def test_measurable_criteria_passes(self):
        """Test that measurable acceptance criteria don't produce info."""
        doc = self._make_valid_doc()
        doc.acceptance_criteria = [
            "All endpoints must return correct HTTP status codes",
            "Test coverage must be >= 80%",
        ]
        report = self.validator.validate(doc)
        measurable_issues = [
            i for i in report.issues
            if i.field.startswith("acceptance_criteria") and "measurable" in i.message.lower()
        ]
        self.assertEqual(len(measurable_issues), 0)

    def test_no_author_info(self):
        """Test that missing author produces an info."""
        doc = self._make_valid_doc()
        doc.author = ""
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.field == "author" and i.severity == "info"
            for i in report.issues
        ))

    def test_report_error_count(self):
        """Test that ValidationReport correctly counts errors."""
        doc = self._make_valid_doc()
        doc.name = ""
        doc.description = ""
        doc.sections = []
        report = self.validator.validate(doc)
        self.assertEqual(len(report.errors), 3)
        self.assertFalse(report.is_valid)

    def test_report_to_dict(self):
        """Test that ValidationReport serializes to dict correctly."""
        doc = self._make_valid_doc()
        report = self.validator.validate(doc)
        d = report.to_dict()
        self.assertIn("is_valid", d)
        self.assertIn("error_count", d)
        self.assertIn("warning_count", d)
        self.assertIn("info_count", d)
        self.assertIn("issues", d)
        self.assertIsInstance(d["issues"], list)

    def test_case_insensitive_duplicate_titles(self):
        """Test that duplicate titles are detected case-insensitively."""
        doc = self._make_valid_doc()
        doc.sections[1].title = "OVERVIEW"  # Same as "Overview" case-insensitively
        report = self.validator.validate(doc)
        self.assertTrue(any(
            i.severity == "warning" and "Duplicate" in i.message
            for i in report.issues
        ))


if __name__ == "__main__":
    unittest.main()
