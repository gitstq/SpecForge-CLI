"""
Unit tests for SpecForge-CLI export engine.

Tests SpecExporter for Markdown, JSON, YAML, and HTML output formats.
"""

import json
import os
import tempfile
import unittest

from specforge.models import SpecDocument, SpecSection
from specforge.exporter import SpecExporter


class TestSpecExporter(unittest.TestCase):
    """Tests for the SpecExporter class."""

    def setUp(self):
        """Set up an exporter and sample document for testing."""
        self.exporter = SpecExporter()
        self.doc = SpecDocument(
            name="Test Project",
            version="2.0.0",
            description="A test project for export testing.",
            author="testuser",
            sections=[
                SpecSection(
                    title="Overview",
                    content="This is the project overview.\nIt has multiple lines.",
                    priority="high",
                    status="approved",
                ),
                SpecSection(
                    title="API",
                    content="API design details.",
                    priority="medium",
                    status="draft",
                ),
            ],
            tech_stack=["Python", "FastAPI", "PostgreSQL"],
            constraints=["No external deps", "RESTful design"],
            acceptance_criteria=["Tests must pass", "Coverage >= 80%"],
        )

    def test_export_markdown(self):
        """Test Markdown export produces valid Markdown."""
        md = self.exporter.export(self.doc, fmt="markdown")
        self.assertIn("# Test Project", md)
        self.assertIn("## Metadata", md)
        self.assertIn("## Tech Stack", md)
        self.assertIn("## Constraints", md)
        self.assertIn("## Sections", md)
        self.assertIn("## Acceptance Criteria", md)
        self.assertIn("Python", md)
        self.assertIn("FastAPI", md)
        self.assertIn("Overview", md)
        self.assertIn("API", md)
        self.assertIn("high", md)
        self.assertIn("approved", md)
        self.assertIn("- [ ] Tests must pass", md)
        self.assertIn("- [ ] Coverage >= 80%", md)

    def test_export_md_alias(self):
        """Test that 'md' is an alias for 'markdown'."""
        md = self.exporter.export(self.doc, fmt="md")
        self.assertIn("# Test Project", md)

    def test_export_json(self):
        """Test JSON export produces valid JSON."""
        json_str = self.exporter.export(self.doc, fmt="json")
        data = json.loads(json_str)
        self.assertEqual(data["name"], "Test Project")
        self.assertEqual(data["version"], "2.0.0")
        self.assertEqual(len(data["sections"]), 2)
        self.assertEqual(data["tech_stack"], ["Python", "FastAPI", "PostgreSQL"])

    def test_export_yaml(self):
        """Test YAML-like export."""
        yaml_str = self.exporter.export(self.doc, fmt="yaml")
        self.assertIn("name:", yaml_str)
        self.assertIn("Test Project", yaml_str)
        self.assertIn("tech_stack:", yaml_str)
        self.assertIn("sections:", yaml_str)

    def test_export_yml_alias(self):
        """Test that 'yml' is an alias for 'yaml'."""
        yaml_str = self.exporter.export(self.doc, fmt="yml")
        self.assertIn("name:", yaml_str)

    def test_export_html(self):
        """Test HTML export produces valid HTML structure."""
        html = self.exporter.export(self.doc, fmt="html")
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("<html", html)
        self.assertIn("</html>", html)
        self.assertIn("<head>", html)
        self.assertIn("</head>", html)
        self.assertIn("<body>", html)
        self.assertIn("</body>", html)
        self.assertIn("Test Project", html)
        self.assertIn("Python", html)
        self.assertIn("Overview", html)
        self.assertIn("high", html)
        self.assertIn("approved", html)
        self.assertIn("<style>", html)

    def test_export_html_escaping(self):
        """Test that HTML export escapes special characters."""
        doc = SpecDocument(
            name="Test <Project>",
            description="A & B < C",
            sections=[SpecSection(title="Test", content="<script>alert('xss')</script>")],
        )
        html = self.exporter.export(doc, fmt="html")
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("A &amp; B", html)

    def test_export_to_file(self):
        """Test exporting to a file."""
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False, mode="w") as f:
            output_path = f.name

        try:
            self.exporter.export(self.doc, fmt="markdown", output_path=output_path)
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertIn("# Test Project", content)
        finally:
            os.unlink(output_path)

    def test_export_unsupported_format(self):
        """Test that unsupported format raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            self.exporter.export(self.doc, fmt="xml")
        self.assertIn("Unsupported format", str(ctx.exception))
        self.assertIn("xml", str(ctx.exception))

    def test_export_empty_doc_markdown(self):
        """Test exporting an empty document to Markdown."""
        doc = SpecDocument(name="Empty", description="Empty doc")
        md = self.exporter.export(doc, fmt="markdown")
        self.assertIn("# Empty", md)

    def test_export_empty_doc_html(self):
        """Test exporting an empty document to HTML."""
        doc = SpecDocument(name="Empty", description="Empty doc")
        html = self.exporter.export(doc, fmt="html")
        self.assertIn("Empty", html)
        self.assertIn("<!DOCTYPE html>", html)

    def test_export_empty_doc_json(self):
        """Test exporting an empty document to JSON."""
        doc = SpecDocument(name="Empty")
        json_str = self.exporter.export(doc, fmt="json")
        data = json.loads(json_str)
        self.assertEqual(data["name"], "Empty")
        self.assertEqual(data["sections"], [])

    def test_export_markdown_checklist(self):
        """Test that acceptance criteria appear as checklists in Markdown."""
        md = self.exporter.export(self.doc, fmt="markdown")
        self.assertIn("- [ ] Tests must pass", md)
        self.assertIn("- [ ] Coverage >= 80%", md)

    def test_export_html_checkboxes(self):
        """Test that acceptance criteria appear as checkboxes in HTML."""
        html = self.exporter.export(self.doc, fmt="html")
        self.assertIn('type="checkbox"', html)

    def test_export_markdown_metadata_table(self):
        """Test that metadata is in a table format in Markdown."""
        md = self.exporter.export(self.doc, fmt="markdown")
        self.assertIn("| Field | Value |", md)
        self.assertIn("| **Version** | 2.0.0 |", md)
        self.assertIn("| **Author** | testuser |", md)

    def test_export_html_standalone(self):
        """Test that HTML export is a standalone page with embedded CSS."""
        html = self.exporter.export(self.doc, fmt="html")
        # Should not reference external resources
        self.assertNotIn("href=", html)  # No external stylesheets
        self.assertIn("<style>", html)   # Has embedded CSS


if __name__ == "__main__":
    unittest.main()
