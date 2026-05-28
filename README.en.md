<p align="center">
  <a href="README.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.en.md">English</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-Zero-success.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Tests-74%20Passed-brightgreen.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-1.0.0-orange.svg" alt="Version">
</p>

<h1 align="center">🔨 SpecForge-CLI</h1>

<p align="center">
  <strong>Lightweight Terminal Spec-Driven Development Engine</strong><br>
  <em>Write specs first, code second — in the age of AI coding</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/🎯 Spec-Driven-Core Philosophy-blue">
  <img src="https://img.shields.io/badge/📦 Zero Deps-Ready to Use-green">
  <img src="https://img.shields.io/badge/🤖 AI Ready-Multi Platform-orange">
  <img src="https://img.shields.io/badge/🌐 i18n-Bilingual EN/CN-purple">
</p>

---

## 🎉 Introduction

**SpecForge-CLI** is a **lightweight terminal spec-driven development engine** built for the AI coding era. As AI coding assistants (Claude, Cursor, Copilot, etc.) become ubiquitous, "Vibe Coding" — casually asking AI to write code without proper specifications — has become a leading cause of code quality degradation.

The core philosophy of SpecForge-CLI is: **Define WHAT and WHY first, then let AI decide HOW.** Through an interactive wizard, multi-project templates, an intelligent validation engine, and AI prompt generators, SpecForge-CLI helps developers write structured specification documents before coding, ensuring AI-generated code meets requirements and maintains quality.

### 💡 Inspiration

Inspired by GitHub's official [spec-kit](https://github.com/github/spec-kit) project, SpecForge-CLI delivers a comprehensive differentiated upgrade on top of its core philosophy:

| Feature | spec-kit | SpecForge-CLI |
|---------|----------|---------------|
| Runtime | Node.js | Python (Zero Dependencies) |
| Interaction | Template files | Interactive TUI Wizard |
| Built-in Templates | Limited | 5+ Project Templates |
| Spec Validation | None | 10 Rules, Smart Validation |
| AI Adaptation | Generic | 5 AI Tool-Specific Optimizations |
| Version Tracking | None | Built-in Diff Engine |
| Export Formats | Markdown | Markdown/JSON/YAML/HTML |

---

## ✨ Key Features

- 🧙 **Interactive TUI Wizard** — 6-step guided spec creation with defaults, validation, and back navigation
- 📋 **5+ Built-in Templates** — Web API, CLI Tool, Library/SDK, Microservice, Full-Stack — ready to use
- ✅ **Smart Validation Engine** — 10 validation rules with error/warning/info severity levels
- 📤 **Multi-format Export** — Export to Markdown, JSON, YAML, and HTML
- 📊 **Version Diff Tracking** — Automatic spec change history with colored terminal diff output
- 🤖 **AI Prompt Generator** — One-click conversion to optimized prompts for Claude/Cursor/Copilot/Windsurf
- 📦 **Zero External Dependencies** — Pure Python standard library, install and go
- 🌐 **Bilingual Support** — Auto-detect system language, adaptive CLI output (English/Chinese)
- 🎨 **Colored Terminal** — ANSI colored output with automatic terminal color capability detection
- 🧪 **74 Unit Tests** — Comprehensive test coverage ensuring code quality

---

## 🚀 Quick Start

### 📋 Requirements

- **Python** >= 3.8
- **OS**: Windows / macOS / Linux
- **No other dependencies** — Pure Python standard library

### 🔧 Installation

```bash
# Install from PyPI (recommended)
pip install specforge-cli

# Or install from source
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install .
```

### ⚡ Quick Usage

```bash
# 1. Initialize SpecForge in your project
specforge init

# 2. Create a new spec with the interactive wizard
specforge new

# 3. Validate spec completeness
specforge validate spec.json

# 4. Export to Markdown
specforge export spec.json -f markdown -o spec.md

# 5. Generate AI coding prompt
specforge export spec.json -f prompt --target claude

# 6. View spec changes
specforge diff spec_v1.json spec_v2.json

# 7. List all available templates
specforge template --list

# 8. Quick create with a template
specforge new --template web-api
```

---

## 📖 Detailed Usage Guide

### 🧙 Interactive Wizard

Run `specforge new` to launch the 6-step interactive wizard:

```
Step 1/6: Project Name
> My Awesome Project

Step 2/6: Project Description (min 10 characters)
> A RESTful API service for managing user accounts

Step 3/6: Tech Stack (comma-separated)
> Python, FastAPI, PostgreSQL, Redis

Step 4/6: Add Feature Modules (enter name, empty to finish)
> User Authentication
> Data Management
> API Gateway
>

Step 5/6: Constraints (enter constraint, empty to finish)
> Response time < 200ms
> Support 1000 concurrent connections
>

Step 6/6: Acceptance Criteria (enter criteria, empty to finish)
> All API endpoints have complete tests
> Documentation coverage 100%
>
```

### 📋 Template System

SpecForge-CLI includes 5 built-in project templates:

| Template | Use Case | Default Modules |
|----------|----------|-----------------|
| `web-api` | RESTful API Service | Auth, Routing, Data Models, Error Handling |
| `cli-tool` | Command Line Tool | Arg Parsing, Config, Logging, Help System |
| `library` | Library/SDK Dev | Public API, Types, Error Handling, Docs |
| `microservice` | Microservice Architecture | Service Discovery, Load Balancing, Message Queue, Health Check |
| `fullstack` | Full-Stack Application | Frontend, Backend, Database, Deployment Config |

```bash
# List all templates
specforge template --list

# Create spec with a template
specforge new --template web-api

# View template details
specforge template --show web-api
```

### ✅ Validation Engine

The validation engine includes 10 rules across three severity levels:

**🔴 Error (Must Fix)**:
- Project name cannot be empty
- At least 1 feature module is required
- Project description must be at least 10 characters

**🟡 Warning (Recommended Fix)**:
- Tech stack not set
- No constraints defined
- No acceptance criteria set
- Module missing priority

**🔵 Info (Optimization Suggestions)**:
- Consider adding a version number
- Consider setting author information
- Consider adding project tags

```bash
# Validate a spec file
specforge validate spec.json

# Validate with verbose output
specforge validate spec.json --verbose
```

### 📤 Export

```bash
# Export to Markdown
specforge export spec.json -f markdown -o spec.md

# Export to JSON
specforge export spec.json -f json -o spec.json

# Export to YAML
specforge export spec.json -f yaml -o spec.yaml

# Export to HTML (standalone viewable)
specforge export spec.json -f html -o spec.html

# Generate AI Prompt
specforge export spec.json -f prompt --target claude
specforge export spec.json -f prompt --target cursor
specforge export spec.json -f prompt --target copilot
specforge export spec.json -f prompt --target windsurf
specforge export spec.json -f prompt --target general
```

### 📊 Version Diff

```bash
# Compare two spec versions
specforge diff spec_v1.json spec_v2.json

# View change history
specforge diff --history
```

---

## 💡 Design Philosophy & Roadmap

### 🎯 Design Principles

1. **Spec-First**: In the AI coding era, structured spec documents are the foundation of code quality
2. **Zero Dependencies**: Pure Python standard library to lower barriers and ensure cross-platform compatibility
3. **Progressive Workflow**: From simple template selection to full interactive creation, meeting diverse needs
4. **AI-Native**: Not replacing AI coding tools, but providing them with high-quality structured input

### 🔧 Tech Stack

- **Python Standard Library**: argparse (CLI), dataclasses (models), json (serialization), unittest (testing)
- **No External Dependencies**: Avoiding version conflicts and installation failures
- **ANSI Colors**: Colored terminal output for enhanced user experience

### 🗺️ Roadmap

- [ ] **v1.1**: Add `specforge import` command for reverse-generating specs from existing projects
- [ ] **v1.2**: Integrate more AI tool prompt templates (Devin, Augment, etc.)
- [ ] **v1.3**: Support collaborative spec editing (Git-based)
- [ ] **v2.0**: Add Web UI for team collaboration
- [ ] **v2.1**: CI/CD integration for automated spec-code consistency validation

---

## 📦 Packaging & Deployment

### 📥 Install from Source

```bash
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install .
```

### 🔨 Development Mode

```bash
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install -e .
```

### 🧪 Run Tests

```bash
cd SpecForge-CLI
python -m unittest discover tests/ -v
```

### 🌍 Compatible Environments

| Environment | Requirements |
|-------------|-------------|
| Python | >= 3.8 |
| OS | Windows 10+ / macOS 10.15+ / Ubuntu 20.04+ |
| Terminal | ANSI color-capable terminal |

---

## 🤝 Contributing

We welcome contributions of all forms! Please follow this workflow:

1. 🍴 Fork this repository
2. 🌿 Create a feature branch: `git checkout -b feature/amazing-feature`
3. 💾 Commit your changes: `git commit -m 'feat: add amazing feature'`
4. 📤 Push the branch: `git push origin feature/amazing-feature`
5. 🎉 Submit a Pull Request

### 📝 Commit Convention

Follow the Angular commit convention:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tooling related

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

```
MIT License

Copyright (c) 2026 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
