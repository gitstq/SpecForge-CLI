# Contributing to SpecForge-CLI

Thank you for your interest in contributing to SpecForge-CLI! This document provides guidelines for contributing to the project.

## Code of Conduct

Be respectful, constructive, and inclusive. We welcome contributions from everyone.

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- A terminal emulator

### Setup

1. Fork the repository
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/SpecForge-CLI.git
   cd SpecForge-CLI
   ```
3. Install in development mode:
   ```bash
   pip install -e .
   ```

### Running Tests

```bash
# Run all tests
python -m unittest discover tests/ -v

# Run a specific test file
python -m unittest tests.test_models -v
python -m unittest tests.test_validator -v
python -m unittest tests.test_exporter -v
```

## Making Changes

### Branch Naming

Use descriptive branch names:
- `feature/your-feature-name`
- `bugfix/your-bugfix-name`
- `docs/your-doc-change`

### Code Style

- Follow PEP 8 guidelines
- Use 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters
- Write docstrings for all public functions and classes
- Use type hints where practical
- Write comments in English

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):
- `feat: add new feature`
- `fix: resolve a bug`
- `docs: update documentation`
- `refactor: restructure code without changing behavior`
- `test: add or update tests`
- `chore: maintenance tasks`

### Key Principles

1. **Zero Dependencies**: SpecForge-CLI must remain zero-dependency. Do not add any external packages.
2. **Standard Library Only**: Use only Python standard library modules.
3. **Backward Compatibility**: Do not break existing APIs without a major version bump.
4. **Error Handling**: Handle errors gracefully with clear, actionable messages.
5. **Cross-Platform**: Ensure code works on Linux, macOS, and Windows.

## Pull Request Process

1. Create a feature branch from `main`
2. Make your changes with clear, focused commits
3. Add tests for new functionality
4. Ensure all tests pass:
   ```bash
   python -m unittest discover tests/ -v
   ```
5. Verify the CLI works:
   ```bash
   python -m specforge --help
   ```
6. Open a Pull Request with a clear description of your changes

## Reporting Bugs

When reporting bugs, please include:
- Python version
- Operating system
- Steps to reproduce
- Expected vs. actual behavior
- Error messages or stack traces (if any)

## Feature Requests

Feature requests are welcome! Please open an issue with:
- A clear description of the proposed feature
- The use case it addresses
- Any examples or references

## License

By contributing to SpecForge-CLI, you agree that your contributions will be licensed under the MIT License.
