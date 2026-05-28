"""
Unit tests for SpecForge-CLI data models.

Tests SpecDocument, SpecSection, and SpecChange serialization,
deserialization, and validation.
"""

import json
import unittest

from specforge.models import SpecDocument, SpecSection, SpecChange


class TestSpecSection(unittest.TestCase):
    """Tests for the SpecSection model."""

    def test_default_values(self):
        """Test that default values are set correctly."""
        section = SpecSection()
        self.assertEqual(section.title, "")
        self.assertEqual(section.content, "")
        self.assertEqual(section.priority, "medium")
        self.assertEqual(section.status, "draft")

    def test_custom_values(self):
        """Test creating a section with custom values."""
        section = SpecSection(
            title="API Endpoints",
            content="List all endpoints here.",
            priority="high",
            status="approved",
        )
        self.assertEqual(section.title, "API Endpoints")
        self.assertEqual(section.content, "List all endpoints here.")
        self.assertEqual(section.priority, "high")
        self.assertEqual(section.status, "approved")

    def test_priority_normalization(self):
        """Test that priority is normalized to lowercase."""
        section = SpecSection(priority="HIGH")
        self.assertEqual(section.priority, "high")

    def test_status_normalization(self):
        """Test that status is normalized to lowercase."""
        section = SpecSection(status="DRAFT")
        self.assertEqual(section.status, "draft")

    def test_is_valid_with_valid_data(self):
        """Test is_valid returns True for valid section."""
        section = SpecSection(title="Test", priority="high", status="draft")
        self.assertTrue(section.is_valid())

    def test_is_valid_with_empty_title(self):
        """Test is_valid returns False for empty title."""
        section = SpecSection(title="", priority="high", status="draft")
        self.assertFalse(section.is_valid())

    def test_is_valid_with_invalid_priority(self):
        """Test is_valid returns False for invalid priority."""
        section = SpecSection(title="Test", priority="invalid", status="draft")
        self.assertFalse(section.is_valid())

    def test_is_valid_with_invalid_status(self):
        """Test is_valid returns False for invalid status."""
        section = SpecSection(title="Test", priority="high", status="invalid")
        self.assertFalse(section.is_valid())

    def test_to_dict(self):
        """Test serialization to dictionary."""
        section = SpecSection(title="Test", content="Content", priority="low", status="review")
        d = section.to_dict()
        self.assertEqual(d["title"], "Test")
        self.assertEqual(d["content"], "Content")
        self.assertEqual(d["priority"], "low")
        self.assertEqual(d["status"], "review")

    def test_from_dict(self):
        """Test deserialization from dictionary."""
        data = {
            "title": "Test",
            "content": "Content",
            "priority": "high",
            "status": "approved",
        }
        section = SpecSection.from_dict(data)
        self.assertEqual(section.title, "Test")
        self.assertEqual(section.content, "Content")
        self.assertEqual(section.priority, "high")
        self.assertEqual(section.status, "approved")

    def test_from_dict_defaults(self):
        """Test from_dict with missing keys uses defaults."""
        section = SpecSection.from_dict({})
        self.assertEqual(section.title, "")
        self.assertEqual(section.priority, "medium")
        self.assertEqual(section.status, "draft")

    def test_to_json(self):
        """Test serialization to JSON string."""
        section = SpecSection(title="Test", content="Content")
        json_str = section.to_json()
        data = json.loads(json_str)
        self.assertEqual(data["title"], "Test")
        self.assertEqual(data["content"], "Content")

    def test_to_yaml(self):
        """Test YAML-like output."""
        section = SpecSection(title="Test Title", content="Some content\nwith newlines")
        yaml_str = section.to_yaml()
        self.assertIn("title:", yaml_str)
        self.assertIn("Test Title", yaml_str)
        self.assertIn("priority:", yaml_str)
        self.assertIn("status:", yaml_str)

    def test_round_trip_dict(self):
        """Test that to_dict -> from_dict preserves data."""
        original = SpecSection(title="API", content="Endpoints", priority="high", status="review")
        restored = SpecSection.from_dict(original.to_dict())
        self.assertEqual(original.title, restored.title)
        self.assertEqual(original.content, restored.content)
        self.assertEqual(original.priority, restored.priority)
        self.assertEqual(original.status, restored.status)


class TestSpecDocument(unittest.TestCase):
    """Tests for the SpecDocument model."""

    def _make_sample_doc(self) -> SpecDocument:
        """Create a sample SpecDocument for testing."""
        return SpecDocument(
            name="Test Project",
            version="1.0.0",
            description="A test project for unit testing.",
            author="testuser",
            sections=[
                SpecSection(title="Overview", content="Project overview.", priority="high"),
                SpecSection(title="API", content="API details.", priority="medium"),
            ],
            tech_stack=["Python", "FastAPI"],
            constraints=["No external deps"],
            acceptance_criteria=["All tests pass"],
        )

    def test_default_values(self):
        """Test default values."""
        doc = SpecDocument()
        self.assertEqual(doc.name, "")
        self.assertEqual(doc.version, "1.0.0")
        self.assertEqual(doc.description, "")
        self.assertEqual(doc.author, "")
        self.assertEqual(doc.sections, [])
        self.assertEqual(doc.tech_stack, [])
        self.assertEqual(doc.constraints, [])
        self.assertEqual(doc.acceptance_criteria, [])
        self.assertIsNotNone(doc.created_at)
        self.assertIsNotNone(doc.updated_at)

    def test_add_section(self):
        """Test adding a section."""
        doc = SpecDocument()
        section = SpecSection(title="Test")
        doc.add_section(section)
        self.assertEqual(len(doc.sections), 1)
        self.assertEqual(doc.sections[0].title, "Test")

    def test_remove_section(self):
        """Test removing a section."""
        doc = self._make_sample_doc()
        self.assertEqual(len(doc.sections), 2)
        doc.remove_section(0)
        self.assertEqual(len(doc.sections), 1)
        self.assertEqual(doc.sections[0].title, "API")

    def test_remove_section_invalid_index(self):
        """Test removing with invalid index does nothing."""
        doc = self._make_sample_doc()
        doc.remove_section(99)
        self.assertEqual(len(doc.sections), 2)

    def test_find_section(self):
        """Test finding a section by title."""
        doc = self._make_sample_doc()
        found = doc.find_section("overview")
        self.assertIsNotNone(found)
        self.assertEqual(found.title, "Overview")

    def test_find_section_not_found(self):
        """Test finding a non-existent section."""
        doc = self._make_sample_doc()
        found = doc.find_section("nonexistent")
        self.assertIsNone(found)

    def test_touch(self):
        """Test that touch updates the timestamp."""
        doc = SpecDocument()
        old_updated = doc.updated_at
        doc.touch()
        # The new timestamp should be >= the old one
        self.assertGreaterEqual(doc.updated_at, old_updated)

    def test_to_dict(self):
        """Test serialization to dictionary."""
        doc = self._make_sample_doc()
        d = doc.to_dict()
        self.assertEqual(d["name"], "Test Project")
        self.assertEqual(d["version"], "1.0.0")
        self.assertEqual(len(d["sections"]), 2)
        self.assertEqual(len(d["tech_stack"]), 2)
        self.assertEqual(len(d["constraints"]), 1)
        self.assertEqual(len(d["acceptance_criteria"]), 1)

    def test_from_dict(self):
        """Test deserialization from dictionary."""
        doc = self._make_sample_doc()
        d = doc.to_dict()
        restored = SpecDocument.from_dict(d)
        self.assertEqual(restored.name, doc.name)
        self.assertEqual(restored.version, doc.version)
        self.assertEqual(restored.description, doc.description)
        self.assertEqual(restored.author, doc.author)
        self.assertEqual(len(restored.sections), len(doc.sections))
        self.assertEqual(restored.tech_stack, doc.tech_stack)
        self.assertEqual(restored.constraints, doc.constraints)
        self.assertEqual(restored.acceptance_criteria, doc.acceptance_criteria)

    def test_from_dict_defaults(self):
        """Test from_dict with minimal data."""
        doc = SpecDocument.from_dict({})
        self.assertEqual(doc.name, "")
        self.assertEqual(doc.version, "1.0.0")
        self.assertEqual(doc.sections, [])

    def test_to_json(self):
        """Test serialization to JSON string."""
        doc = self._make_sample_doc()
        json_str = doc.to_json()
        data = json.loads(json_str)
        self.assertEqual(data["name"], "Test Project")

    def test_from_json(self):
        """Test deserialization from JSON string."""
        doc = self._make_sample_doc()
        json_str = doc.to_json()
        restored = SpecDocument.from_json(json_str)
        self.assertEqual(restored.name, doc.name)
        self.assertEqual(len(restored.sections), len(doc.sections))

    def test_to_yaml(self):
        """Test YAML-like output."""
        doc = self._make_sample_doc()
        yaml_str = doc.to_yaml()
        self.assertIn("name:", yaml_str)
        self.assertIn("Test Project", yaml_str)
        self.assertIn("tech_stack:", yaml_str)
        self.assertIn("sections:", yaml_str)

    def test_round_trip_json(self):
        """Test that to_json -> from_json preserves data."""
        original = self._make_sample_doc()
        restored = SpecDocument.from_json(original.to_json())
        self.assertEqual(original.name, restored.name)
        self.assertEqual(original.description, restored.description)
        self.assertEqual(len(original.sections), len(restored.sections))
        for orig_s, rest_s in zip(original.sections, restored.sections):
            self.assertEqual(orig_s.title, rest_s.title)
            self.assertEqual(orig_s.content, rest_s.content)
            self.assertEqual(orig_s.priority, rest_s.priority)
            self.assertEqual(orig_s.status, rest_s.status)

    def test_empty_sections_list(self):
        """Test that sections default to empty list."""
        doc = SpecDocument.from_dict({"sections": []})
        self.assertEqual(doc.sections, [])


class TestSpecChange(unittest.TestCase):
    """Tests for the SpecChange model."""

    def test_default_values(self):
        """Test default values."""
        change = SpecChange()
        self.assertEqual(change.change_type, "modified")
        self.assertEqual(change.section_title, "")
        self.assertEqual(change.field_name, "")
        self.assertEqual(change.old_value, "")
        self.assertEqual(change.new_value, "")

    def test_custom_values(self):
        """Test creating a change with custom values."""
        change = SpecChange(
            change_type="added",
            section_title="API",
            field_name="content",
            old_value="",
            new_value="New content",
        )
        self.assertEqual(change.change_type, "added")
        self.assertEqual(change.section_title, "API")
        self.assertEqual(change.new_value, "New content")

    def test_change_type_normalization(self):
        """Test that change_type is normalized to lowercase."""
        change = SpecChange(change_type="ADDED")
        self.assertEqual(change.change_type, "added")

    def test_to_dict(self):
        """Test serialization to dictionary."""
        change = SpecChange(
            change_type="removed",
            section_title="Test",
            field_name="priority",
            old_value="high",
            new_value="low",
        )
        d = change.to_dict()
        self.assertEqual(d["change_type"], "removed")
        self.assertEqual(d["section_title"], "Test")
        self.assertEqual(d["field_name"], "priority")
        self.assertEqual(d["old_value"], "high")
        self.assertEqual(d["new_value"], "low")

    def test_from_dict(self):
        """Test deserialization from dictionary."""
        data = {
            "change_type": "modified",
            "section_title": "Overview",
            "field": "content",
            "old_value": "Old",
            "new_value": "New",
        }
        change = SpecChange.from_dict(data)
        self.assertEqual(change.change_type, "modified")
        self.assertEqual(change.section_title, "Overview")
        self.assertEqual(change.old_value, "Old")
        self.assertEqual(change.new_value, "New")

    def test_to_json(self):
        """Test serialization to JSON."""
        change = SpecChange(change_type="added", section_title="Test")
        json_str = change.to_json()
        data = json.loads(json_str)
        self.assertEqual(data["change_type"], "added")

    def test_to_yaml(self):
        """Test YAML-like output."""
        change = SpecChange(change_type="modified", section_title="Test")
        yaml_str = change.to_yaml()
        self.assertIn("change_type: modified", yaml_str)
        self.assertIn("Test", yaml_str)

    def test_round_trip(self):
        """Test round-trip serialization."""
        original = SpecChange(
            change_type="added",
            section_title="API",
            field_name="section",
            old_value="",
            new_value="Content here",
        )
        restored = SpecChange.from_dict(original.to_dict())
        self.assertEqual(original.change_type, restored.change_type)
        self.assertEqual(original.section_title, restored.section_title)
        self.assertEqual(original.field_name, restored.field_name)
        self.assertEqual(original.old_value, restored.old_value)
        self.assertEqual(original.new_value, restored.new_value)


if __name__ == "__main__":
    unittest.main()
