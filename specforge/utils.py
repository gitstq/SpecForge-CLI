"""
Utility functions and constants for SpecForge-CLI.

Provides ANSI color codes, terminal helpers, file I/O utilities,
and bilingual (EN/CN) message support.
"""

import json
import os
import sys
from datetime import datetime, timezone


# ---------------------------------------------------------------------------
# ANSI Color Codes
# ---------------------------------------------------------------------------

class Color:
    """ANSI escape code constants for terminal coloring."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    GRAY = "\033[90m"

    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


def supports_color():
    """Check if the terminal supports ANSI color codes."""
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("SPECFORGE_NO_COLOR"):
        return False
    if sys.platform == "win32":
        return os.environ.get("ANSICON") is not None or "256color" in os.environ.get("TERM", "")
    if not hasattr(sys.stdout, "isatty"):
        return False
    return sys.stdout.isatty()


# Global flag for color support
USE_COLOR = supports_color()


def colorize(text, color_code):
    """Apply ANSI color to text if color is supported."""
    if USE_COLOR:
        return f"{color_code}{text}{Color.RESET}"
    return text


def bold(text):
    """Return bold-styled text."""
    return colorize(text, Color.BOLD)


def red(text):
    """Return red-colored text."""
    return colorize(text, Color.RED)


def green(text):
    """Return green-colored text."""
    return colorize(text, Color.GREEN)


def yellow(text):
    """Return yellow-colored text."""
    return colorize(text, Color.YELLOW)


def blue(text):
    """Return blue-colored text."""
    return colorize(text, Color.BLUE)


def cyan(text):
    """Return cyan-colored text."""
    return colorize(text, Color.CYAN)


def magenta(text):
    """Return magenta-colored text."""
    return colorize(text, Color.MAGENTA)


def dim(text):
    """Return dim-styled text."""
    return colorize(text, Color.DIM)


def underline(text):
    """Return underlined text."""
    return colorize(text, Color.UNDERLINE)


# ---------------------------------------------------------------------------
# Bilingual Messages (EN / CN)
# ---------------------------------------------------------------------------

def _detect_lang():
    """Detect preferred language from environment variables."""
    lang = os.environ.get("LANG", "").lower()
    lc_all = os.environ.get("LC_ALL", "").lower()
    lc_messages = os.environ.get("LC_MESSAGES", "").lower()
    combined = f"{lang} {lc_all} {lc_messages}"
    if "zh" in combined:
        return "cn"
    return "en"


LANG = _detect_lang()


class Messages:
    """Bilingual message strings."""

    MSG = {
        "en": {
            "banner_title": "SpecForge-CLI",
            "banner_subtitle": "Spec-Driven Development Engine",
            "banner_version": "v1.0.0",
            "success": "SUCCESS",
            "error": "ERROR",
            "warning": "WARNING",
            "info": "INFO",
            "spec_created": "Specification created successfully!",
            "spec_validated": "Validation complete.",
            "spec_exported": "Export complete.",
            "no_spec_found": "No specification files found.",
            "file_not_found": "File not found: {path}",
            "invalid_spec": "Invalid specification file: {path}",
            "init_success": "SpecForge project initialized in {path}",
            "init_exists": "SpecForge project already initialized.",
            "step": "Step {current}/{total}",
            "back": "(type 'back' to go back, 'quit' to exit)",
            "enter_project_name": "Enter project name",
            "enter_description": "Enter project description",
            "enter_tech_stack": "Enter tech stack (comma-separated)",
            "enter_constraints": "Enter constraints (one per line, empty line to finish)",
            "enter_acceptance": "Enter acceptance criteria (one per line, empty line to finish)",
            "enter_section_title": "Enter section title",
            "enter_section_content": "Enter section content",
            "enter_section_priority": "Enter priority (high/medium/low)",
            "invalid_priority": "Invalid priority. Use: high, medium, or low.",
            "validation_passed": "All validations passed!",
            "validation_failed": "Validation failed with {count} error(s).",
            "export_format": "Export format: {format}",
            "diff_no_changes": "No differences found.",
            "diff_sections_added": "Sections added: {count}",
            "diff_sections_removed": "Sections removed: {count}",
            "diff_sections_modified": "Sections modified: {count}",
            "prompt_generated": "AI prompt generated for {target}.",
            "template_list": "Available templates:",
            "template_use": "Using template: {name}",
            "confirm_save": "Save specification? (y/n)",
            "save_path": "Save to path",
            "default_save_path": "Default: {path}",
        },
        "cn": {
            "banner_title": "SpecForge-CLI",
            "banner_subtitle": "规范驱动开发引擎",
            "banner_version": "v1.0.0",
            "success": "成功",
            "error": "错误",
            "warning": "警告",
            "info": "信息",
            "spec_created": "规范文档创建成功！",
            "spec_validated": "验证完成。",
            "spec_exported": "导出完成。",
            "no_spec_found": "未找到规范文件。",
            "file_not_found": "文件未找到：{path}",
            "invalid_spec": "无效的规范文件：{path}",
            "init_success": "SpecForge 项目已在 {path} 初始化",
            "init_exists": "SpecForge 项目已初始化。",
            "step": "第 {current}/{total} 步",
            "back": "（输入 'back' 返回上一步，输入 'quit' 退出）",
            "enter_project_name": "输入项目名称",
            "enter_description": "输入项目描述",
            "enter_tech_stack": "输入技术栈（逗号分隔）",
            "enter_constraints": "输入约束条件（每行一条，空行结束）",
            "enter_acceptance": "输入验收标准（每行一条，空行结束）",
            "enter_section_title": "输入章节标题",
            "enter_section_content": "输入章节内容",
            "enter_section_priority": "输入优先级（high/medium/low）",
            "invalid_priority": "无效优先级，请使用：high、medium 或 low。",
            "validation_passed": "所有验证通过！",
            "validation_failed": "验证失败，共 {count} 个错误。",
            "export_format": "导出格式：{format}",
            "diff_no_changes": "未发现差异。",
            "diff_sections_added": "新增章节：{count}",
            "diff_sections_removed": "删除章节：{count}",
            "diff_sections_modified": "修改章节：{count}",
            "prompt_generated": "已为 {target} 生成 AI 提示词。",
            "template_list": "可用模板：",
            "template_use": "使用模板：{name}",
            "confirm_save": "保存规范文档？(y/n)",
            "save_path": "保存路径",
            "default_save_path": "默认：{path}",
        },
    }

    @classmethod
    def get(cls, key, **kwargs):
        """Get a message in the current language, with optional formatting."""
        msg = cls.MSG.get(LANG, cls.MSG["en"]).get(key, cls.MSG["en"].get(key, key))
        if kwargs:
            return msg.format(**kwargs)
        return msg


# ---------------------------------------------------------------------------
# Print Helpers
# ---------------------------------------------------------------------------

def print_banner():
    """Print the SpecForge-CLI ASCII art banner."""
    banner = r"""
    ____                  __        ____
   / __ \____  ____  ____/ /_____ _/ / /
  / /_/ / __ \/ __ \/ __  / ___/ // / /
 / _, _/ /_/ / / / / /_/ / /   / // / /
/_/ |_|\____/_/ /_/\__,_/_/   /_//_/_/
    """
    title = Messages.get("banner_title")
    subtitle = Messages.get("banner_subtitle")
    version = Messages.get("banner_version")
    print(cyan(banner))
    print(f"  {bold(title)} - {subtitle} {dim(version)}")
    print()


def print_success(msg):
    """Print a success message with green coloring."""
    label = Messages.get("success")
    print(f"  {green(bold(f'[{label}]'))} {msg}")


def print_error(msg):
    """Print an error message with red coloring."""
    label = Messages.get("error")
    print(f"  {red(bold(f'[{label}]'))} {msg}", file=sys.stderr)


def print_warning(msg):
    """Print a warning message with yellow coloring."""
    label = Messages.get("warning")
    print(f"  {yellow(bold(f'[{label}]'))} {msg}")


def print_info(msg):
    """Print an info message with blue coloring."""
    label = Messages.get("info")
    print(f"  {blue(bold(f'[{label}]'))} {msg}")


# ---------------------------------------------------------------------------
# File I/O Helpers
# ---------------------------------------------------------------------------

SPECFORGE_DIR = ".specforge"
SPECFORGE_CONFIG = os.path.join(SPECFORGE_DIR, "config.json")
SPECFORGE_HISTORY = os.path.join(SPECFORGE_DIR, "history.json")
SPECS_DIR = os.path.join(SPECFORGE_DIR, "specs")


def ensure_specforge_dir(base_path="."):
    """Ensure the .specforge directory structure exists."""
    abs_base = os.path.abspath(base_path)
    dirs = [
        os.path.join(abs_base, SPECFORGE_DIR),
        os.path.join(abs_base, SPECS_DIR),
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)

    config_path = os.path.join(abs_base, SPECFORGE_CONFIG)
    if not os.path.exists(config_path):
        config = {
            "version": "1.0.0",
            "created_at": now_iso(),
            "language": LANG,
        }
        write_json(config_path, config)

    return os.path.join(abs_base, SPECFORGE_DIR)


def is_specforge_project(base_path="."):
    """Check if the current directory is a SpecForge project."""
    return os.path.isdir(os.path.join(base_path, SPECFORGE_DIR))


def read_json(filepath):
    """Safely read and parse a JSON file."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError as e:
        print_error(f"Invalid JSON in {filepath}: {e}")
        return None


def write_json(filepath, data):
    """Safely write data to a JSON file with pretty printing."""
    os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def read_file(filepath):
    """Read a text file and return its contents."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None
    except IOError as e:
        print_error(f"Cannot read file {filepath}: {e}")
        return None


def write_file(filepath, content):
    """Write content to a text file."""
    os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------------------
# Timestamp Helpers
# ---------------------------------------------------------------------------

def now_iso():
    """Return the current UTC time in ISO 8601 format."""
    return datetime.now(timezone.utc).isoformat()


def format_timestamp(iso_str):
    """Format an ISO timestamp for human-readable display."""
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M:%S UTC")
    except (ValueError, AttributeError):
        return str(iso_str)


# ---------------------------------------------------------------------------
# Spec File Helpers
# ---------------------------------------------------------------------------

def list_spec_files(base_path="."):
    """List all spec JSON files in the .specforge/specs directory."""
    specs_path = os.path.join(base_path, SPECS_DIR)
    if not os.path.isdir(specs_path):
        return []
    files = []
    for fname in sorted(os.listdir(specs_path)):
        if fname.endswith(".json"):
            files.append(os.path.join(specs_path, fname))
    return files


def get_spec_save_path(name, base_path="."):
    """Generate a file path for a spec given its name."""
    safe_name = name.lower().replace(" ", "-").replace("_", "-")
    safe_name = "".join(c for c in safe_name if c.isalnum() or c == "-")
    return os.path.join(base_path, SPECS_DIR, f"{safe_name}.json")
