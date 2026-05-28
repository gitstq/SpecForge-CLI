"""
CLI entry point for SpecForge-CLI.

Provides the main command-line interface using argparse.
Commands: init, new, validate, export, diff, list, template.

Zero external dependencies - uses only Python standard library.
"""

import argparse
import os
import sys

from specforge import __version__
from specforge.models import SpecDocument
from specforge.validator import SpecValidator
from specforge.exporter import SpecExporter
from specforge.differ import SpecDiffer
from specforge.templates import TemplateManager
from specforge.wizard import InteractiveWizard
from specforge.prompt_gen import PromptGenerator
from specforge.utils import (
    print_banner, print_success, print_error, print_warning, print_info,
    read_json, write_json, write_file, read_file,
    ensure_specforge_dir, is_specforge_project,
    list_spec_files, get_spec_save_path,
    SPECFORGE_DIR, SPECS_DIR,
    bold, cyan, green, yellow, red, dim,
    Messages, format_timestamp,
)


def cmd_init(args):
    """Initialize a new SpecForge project in the current directory."""
    if is_specforge_project():
        print_warning(Messages.get("init_exists"))
        return

    specforge_path = ensure_specforge_dir()
    print_success(Messages.get("init_success", path=os.path.abspath(SPECFORGE_DIR)))
    print_info(f"Specs directory: {os.path.abspath(SPECS_DIR)}")


def cmd_new(args):
    """Create a new specification using the interactive wizard."""
    if not is_specforge_project():
        print_error("Not a SpecForge project. Run 'specforge init' first.")
        sys.exit(1)

    ensure_specforge_dir()

    wizard = InteractiveWizard()
    template_data = None

    # Check if a template was specified
    if args.template:
        tm = TemplateManager()
        if not tm.has_template(args.template):
            print_error(f"Template '{args.template}' not found.")
            print_info("Run 'specforge template --list' to see available templates.")
            sys.exit(1)
        template = tm.get_template(args.template)
        template_data = template
        print_info(Messages.get("template_use", name=template["display_name"]))

    # Run the wizard
    spec = wizard.run(template_data=template_data)
    if spec is None:
        return

    # Save the spec
    save_path = get_spec_save_path(spec.name)
    write_json(save_path, spec.to_dict())
    print_success(Messages.get("spec_created"))
    print_info(f"Saved to: {save_path}")


def cmd_validate(args):
    """Validate a specification file."""
    filepath = args.file
    if not filepath:
        # Try to find spec files
        specs = list_spec_files()
        if len(specs) == 1:
            filepath = specs[0]
        elif len(specs) > 1:
            print_error("Multiple spec files found. Please specify one:")
            for s in specs:
                print(f"  {dim(s)}")
            sys.exit(1)
        else:
            print_error(Messages.get("no_spec_found"))
            print_info("Run 'specforge init' and 'specforge new' first.")
            sys.exit(1)

    data = read_json(filepath)
    if data is None:
        print_error(Messages.get("invalid_spec", path=filepath))
        sys.exit(1)

    spec = SpecDocument.from_dict(data)
    validator = SpecValidator()
    report = validator.validate(spec)

    # Print report
    print()
    print(f"  {bold('Validation Report')} - {spec.name} v{spec.version}")
    print(f"  {'─' * 50}")

    if report.errors:
        print()
        for issue in report.errors:
            print(f"  {red(bold('[ERROR]'))} {issue.field}: {issue.message}")
            if issue.suggestion:
                print(f"          {dim(f'Suggestion: {issue.suggestion}')}")

    if report.warnings:
        print()
        for issue in report.warnings:
            print(f"  {yellow(bold('[WARN]'))} {issue.field}: {issue.message}")
            if issue.suggestion:
                print(f"          {dim(f'Suggestion: {issue.suggestion}')}")

    if report.infos:
        print()
        for issue in report.infos:
            print(f"  {cyan(bold('[INFO]'))} {issue.field}: {issue.message}")
            if issue.suggestion:
                print(f"          {dim(f'Suggestion: {issue.suggestion}')}")

    print()
    if report.is_valid:
        print_success(Messages.get("validation_passed"))
    else:
        print_error(Messages.get("validation_failed", count=len(report.errors)))
        sys.exit(1)


def cmd_export(args):
    """Export a specification to various formats."""
    filepath = args.file
    if not filepath:
        specs = list_spec_files()
        if len(specs) == 1:
            filepath = specs[0]
        elif len(specs) > 1:
            print_error("Multiple spec files found. Please specify one:")
            for s in specs:
                print(f"  {dim(s)}")
            sys.exit(1)
        else:
            print_error(Messages.get("no_spec_found"))
            sys.exit(1)

    data = read_json(filepath)
    if data is None:
        print_error(Messages.get("invalid_spec", path=filepath))
        sys.exit(1)

    spec = SpecDocument.from_dict(data)
    exporter = SpecExporter()

    fmt = args.format or "markdown"
    output_path = args.output

    try:
        content = exporter.export(spec, fmt=fmt, output_path=output_path)
    except ValueError as e:
        print_error(str(e))
        sys.exit(1)

    print_info(Messages.get("export_format", format=fmt))
    if output_path:
        print_success(Messages.get("spec_exported"))
        print_info(f"Saved to: {output_path}")
    else:
        # Print to stdout
        print()
        print(content)


def cmd_diff(args):
    """Compare two specification files."""
    file_a = args.file_a
    file_b = args.file_b

    if not file_a or not file_b:
        print_error("Two spec files are required for diff.")
        print_info("Usage: specforge diff <file_a> <file_b>")
        sys.exit(1)

    differ = SpecDiffer()

    try:
        changes = differ.diff_files(file_a, file_b)
    except FileNotFoundError as e:
        print_error(str(e))
        sys.exit(1)

    differ.print_diff(changes)

    # Save to history if requested
    if args.save:
        spec_a_data = read_json(file_a)
        spec_b_data = read_json(file_b)
        spec_name = spec_b_data.get("name", "unknown") if spec_b_data else "unknown"
        old_version = spec_a_data.get("version", "") if spec_a_data else ""
        new_version = spec_b_data.get("version", "") if spec_b_data else ""
        differ.save_history(spec_name, changes, old_version, new_version)
        print_success("Diff saved to history.")


def cmd_list(args):
    """List all specifications in the current project."""
    if not is_specforge_project():
        print_error("Not a SpecForge project. Run 'specforge init' first.")
        sys.exit(1)

    specs = list_spec_files()
    if not specs:
        print_info(Messages.get("no_spec_found"))
        return

    print()
    print(f"  {bold('Specifications')} ({len(specs)} found)")
    print(f"  {'─' * 50}")

    for filepath in specs:
        data = read_json(filepath)
        if data is None:
            continue

        name = data.get("name", "Unknown")
        version = data.get("version", "N/A")
        desc = data.get("description", "")
        updated = data.get("updated_at", "")
        section_count = len(data.get("sections", []))

        print()
        print(f"  {bold(cyan(name))} {dim(f'v{version}')}")
        if desc:
            display_desc = desc[:60] + ("..." if len(desc) > 60 else "")
            print(f"    {dim(display_desc)}")
        print(
            f"    {dim(f'{section_count} section(s) | Updated: {format_timestamp(updated)}')}"
        )
        print(f"    {dim(filepath)}")

    print()


def cmd_template(args):
    """List or use specification templates."""
    tm = TemplateManager()

    if args.list:
        templates = tm.list_templates()
        print()
        print(Messages.get("template_list"))
        print(f"  {'─' * 60}")
        for tmpl in templates:
            print()
            print(f"  {bold(cyan(tmpl['name']))} - {tmpl['display_name']}")
            print(f"    {tmpl['description']}")
            tech_preview = ", ".join(tmpl["tech_stack"][:4])
            section_info = f'{tmpl["section_count"]} section(s) | Tech: {tech_preview}'
            print(f"    {dim(section_info)}")
        print()
    elif args.use:
        if not tm.has_template(args.use):
            print_error(f"Template '{args.use}' not found.")
            print_info("Run 'specforge template --list' to see available templates.")
            sys.exit(1)
        # Use the template with the 'new' command
        print_info(f"Template '{args.use}' selected. Use: specforge new --template {args.use}")
    else:
        # Default: list templates
        args.list = True
        cmd_template(args)


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for SpecForge-CLI."""
    parser = argparse.ArgumentParser(
        prog="specforge",
        description="SpecForge-CLI - Spec-Driven Development Engine",
        epilog="Use 'specforge <command> --help' for detailed help on each command.",
    )
    parser.add_argument(
        "-V", "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # init
    sub_init = subparsers.add_parser(
        "init",
        help="Initialize a new SpecForge project",
        description="Create a .specforge/ directory with configuration.",
    )

    # new
    sub_new = subparsers.add_parser(
        "new",
        help="Create a new specification",
        description="Launch the interactive wizard to create a new spec.",
    )
    sub_new.add_argument(
        "-t", "--template",
        type=str,
        default=None,
        help="Use a built-in template (web-api, cli-tool, library, microservice, fullstack)",
    )

    # validate
    sub_validate = subparsers.add_parser(
        "validate",
        help="Validate a specification file",
        description="Check a spec for completeness and quality issues.",
    )
    sub_validate.add_argument(
        "file",
        nargs="?",
        help="Path to the spec file to validate (default: auto-detect)",
    )

    # export
    sub_export = subparsers.add_parser(
        "export",
        help="Export a specification to various formats",
        description="Export a spec to Markdown, JSON, YAML, or HTML.",
    )
    sub_export.add_argument(
        "file",
        nargs="?",
        help="Path to the spec file to export (default: auto-detect)",
    )
    sub_export.add_argument(
        "-f", "--format",
        type=str,
        default="markdown",
        choices=["markdown", "md", "json", "yaml", "yml", "html"],
        help="Output format (default: markdown)",
    )
    sub_export.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Output file path (default: stdout)",
    )

    # diff
    sub_diff = subparsers.add_parser(
        "diff",
        help="Compare two specification versions",
        description="Show differences between two spec files.",
    )
    sub_diff.add_argument(
        "file_a",
        help="Path to the first (old) spec file",
    )
    sub_diff.add_argument(
        "file_b",
        help="Path to the second (new) spec file",
    )
    sub_diff.add_argument(
        "--save",
        action="store_true",
        help="Save the diff to history",
    )

    # list
    sub_list = subparsers.add_parser(
        "list",
        help="List all specifications in the current project",
        description="Show all spec files in the .specforge/specs/ directory.",
    )

    # template
    sub_template = subparsers.add_parser(
        "template",
        help="List or use specification templates",
        description="Show available templates or select one for use.",
    )
    sub_template.add_argument(
        "--list",
        action="store_true",
        help="List all available templates",
    )
    sub_template.add_argument(
        "--use",
        type=str,
        metavar="NAME",
        help="Select a template to use with 'specforge new'",
    )

    return parser


def main():
    """Main entry point for SpecForge-CLI."""
    parser = build_parser()
    args = parser.parse_args()

    # Show banner if no command or help requested
    if not args.command:
        print_banner()
        parser.print_help()
        return

    # Dispatch to command handler
    commands = {
        "init": cmd_init,
        "new": cmd_new,
        "validate": cmd_validate,
        "export": cmd_export,
        "diff": cmd_diff,
        "list": cmd_list,
        "template": cmd_template,
    }

    handler = commands.get(args.command)
    if handler is None:
        print_error(f"Unknown command: {args.command}")
        parser.print_help()
        sys.exit(1)

    handler(args)


if __name__ == "__main__":
    main()
