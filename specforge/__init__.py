"""
SpecForge-CLI - A lightweight, zero-dependency spec-driven development engine for the terminal.

Helps developers write structured specification documents BEFORE coding,
especially in the AI coding era.
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__license__ = "MIT"

from specforge.models import SpecDocument, SpecSection, SpecChange
from specforge.validator import SpecValidator
from specforge.exporter import SpecExporter
from specforge.differ import SpecDiffer
from specforge.templates import TemplateManager
from specforge.wizard import InteractiveWizard
from specforge.prompt_gen import PromptGenerator

__all__ = [
    "SpecDocument",
    "SpecSection",
    "SpecChange",
    "SpecValidator",
    "SpecExporter",
    "SpecDiffer",
    "TemplateManager",
    "InteractiveWizard",
    "PromptGenerator",
]
