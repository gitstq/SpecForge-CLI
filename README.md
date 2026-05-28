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
  <strong>轻量级终端规格驱动开发引擎</strong><br>
  <em>在AI编码时代，先写规格，再写代码</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/🎯 规格驱动-核心理念-blue">
  <img src="https://img.shields.io/badge/📦 零依赖-开箱即用-green">
  <img src="https://img.shields.io/badge/🤖 AI适配-多平台-orange">
  <img src="https://img.shields.io/badge/🌐 多语言-中英双语-purple">
</p>

---

## 🎉 项目介绍

**SpecForge-CLI** 是一款专为AI编码时代打造的**轻量级终端规格驱动开发引擎**。在AI编码助手（Claude、Cursor、Copilot等）日益普及的今天，"随意让AI写代码"（Vibe Coding）已成为代码质量下降的主要元凶。

SpecForge-CLI 的核心理念是：**先定义"做什么"和"为什么做"，再让AI决定"怎么做"**。通过交互式向导、多项目模板、智能验证引擎和AI Prompt生成器，帮助开发者在编码前编写结构化的规格说明文档，确保AI生成的代码符合需求、质量可控。

### 💡 灵感来源

受 GitHub 官方 [spec-kit](https://github.com/github/spec-kit) 项目的启发，SpecForge-CLI 在其核心理念基础上进行了全面差异化升级：

| 特性 | spec-kit | SpecForge-CLI |
|------|----------|---------------|
| 运行环境 | Node.js | Python（零依赖） |
| 交互方式 | 模板文件 | 交互式TUI向导 |
| 内置模板 | 有限 | 5+项目模板 |
| 规格验证 | 无 | 10条规则智能验证 |
| AI适配 | 通用 | 5种AI工具专属优化 |
| 版本追踪 | 无 | 内置Diff引擎 |
| 导出格式 | Markdown | Markdown/JSON/YAML/HTML |

---

## ✨ 核心特性

- 🧙 **交互式TUI向导** — 6步引导式规格编写体验，支持默认值、验证和回退导航
- 📋 **5+内置模板** — Web API、CLI工具、库/SDK、微服务、全栈应用，开箱即用
- ✅ **智能验证引擎** — 10条验证规则，error/warning/info三级提示，确保规格完整性
- 📤 **多格式导出** — 支持Markdown、JSON、YAML、HTML四种格式导出
- 📊 **版本Diff追踪** — 自动追踪规格变更历史，彩色终端差异对比
- 🤖 **AI Prompt生成** — 将规格一键转换为适配Claude/Cursor/Copilot/Windsurf的优化Prompt
- 📦 **零外部依赖** — 纯Python标准库实现，pip install即可使用
- 🌐 **中英双语** — 自动检测系统语言，CLI输出自适应切换
- 🎨 **彩色终端** — ANSI彩色输出，支持自动检测终端颜色能力
- 🧪 **74个单元测试** — 完整的测试覆盖，确保代码质量

---

## 🚀 快速开始

### 📋 环境要求

- **Python** >= 3.8
- **操作系统**：Windows / macOS / Linux
- **无其他依赖** — 纯Python标准库

### 🔧 安装

```bash
# 从PyPI安装（推荐）
pip install specforge-cli

# 或从源码安装
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install .
```

### ⚡ 快速使用

```bash
# 1. 在项目中初始化SpecForge
specforge init

# 2. 使用交互式向导创建新规格
specforge new

# 3. 验证规格完整性
specforge validate spec.json

# 4. 导出为Markdown
specforge export spec.json -f markdown -o spec.md

# 5. 生成AI编码Prompt
specforge export spec.json -f prompt --target claude

# 6. 查看规格变更
specforge diff spec_v1.json spec_v2.json

# 7. 列出所有可用模板
specforge template --list

# 8. 使用模板快速创建
specforge new --template web-api
```

---

## 📖 详细使用指南

### 🧙 交互式向导

运行 `specforge new` 启动6步交互式向导：

```
Step 1/6: 项目名称
> My Awesome Project

Step 2/6: 项目描述（至少10个字符）
> A RESTful API service for managing user accounts

Step 3/6: 技术栈（逗号分隔）
> Python, FastAPI, PostgreSQL, Redis

Step 4/6: 添加功能模块（输入名称，留空结束）
> 用户认证
> 数据管理
> API网关
>

Step 5/6: 约束条件（输入约束，留空结束）
> 响应时间 < 200ms
> 支持1000并发
>

Step 6/6: 验收标准（输入标准，留空结束）
> 所有API端点有完整测试
> 文档覆盖率100%
>
```

### 📋 模板系统

SpecForge-CLI 内置5种项目模板：

| 模板 | 适用场景 | 预设模块 |
|------|----------|----------|
| `web-api` | RESTful API服务 | 认证、路由、数据模型、错误处理 |
| `cli-tool` | 命令行工具 | 参数解析、配置管理、日志、帮助系统 |
| `library` | 库/SDK开发 | 公共API、类型定义、错误处理、文档 |
| `microservice` | 微服务架构 | 服务发现、负载均衡、消息队列、健康检查 |
| `fullstack` | 全栈应用 | 前端、后端、数据库、部署配置 |

```bash
# 查看所有模板
specforge template --list

# 使用模板创建规格
specforge new --template web-api

# 查看模板详情
specforge template --show web-api
```

### ✅ 验证引擎

验证引擎包含10条规则，分为三个级别：

**🔴 Error（必须修复）**：
- 项目名称不能为空
- 至少需要1个功能模块
- 项目描述至少10个字符

**🟡 Warning（建议修复）**：
- 未设置技术栈
- 未定义约束条件
- 未设置验收标准
- 模块缺少优先级

**🔵 Info（优化建议）**：
- 建议添加版本号
- 建议设置作者信息
- 建议添加项目标签

```bash
# 验证规格文件
specforge validate spec.json

# 验证并显示详细信息
specforge validate spec.json --verbose
```

### 📤 导出功能

```bash
# 导出为Markdown
specforge export spec.json -f markdown -o spec.md

# 导出为JSON
specforge export spec.json -f json -o spec.json

# 导出为YAML
specforge export spec.json -f yaml -o spec.yaml

# 导出为HTML（独立可查看）
specforge export spec.json -f html -o spec.html

# 生成AI Prompt
specforge export spec.json -f prompt --target claude
specforge export spec.json -f prompt --target cursor
specforge export spec.json -f prompt --target copilot
specforge export spec.json -f prompt --target windsurf
specforge export spec.json -f prompt --target general
```

### 📊 版本Diff

```bash
# 对比两个规格版本
specforge diff spec_v1.json spec_v2.json

# 查看变更历史
specforge diff --history
```

---

## 💡 设计思路与迭代规划

### 🎯 设计理念

1. **规格优先（Spec-First）**：在AI编码时代，结构化的规格文档是代码质量的基石
2. **零依赖原则**：使用纯Python标准库，降低使用门槛，确保跨平台兼容
3. **渐进式工作流**：从简单的模板选择到完整的交互式编写，满足不同场景需求
4. **AI原生适配**：不是替代AI编码工具，而是为AI编码工具提供高质量的输入

### 🔧 技术选型

- **Python标准库**：argparse（CLI）、dataclasses（数据模型）、json（序列化）、unittest（测试）
- **无外部依赖**：避免版本冲突、安装失败等问题
- **ANSI颜色**：终端彩色输出，提升用户体验

### 🗺️ 后续迭代计划

- [ ] **v1.1**：添加 `specforge import` 命令，支持从现有项目逆向生成规格
- [ ] **v1.2**：集成更多AI工具Prompt模板（Devin、Augment等）
- [ ] **v1.3**：支持规格文档协作编辑（基于Git）
- [ ] **v2.0**：添加Web UI界面，支持团队协作
- [ ] **v2.1**：集成CI/CD，自动验证规格与代码的一致性

---

## 📦 打包与部署指南

### 📥 从源码安装

```bash
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install .
```

### 🔨 开发模式安装

```bash
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install -e .
```

### 🧪 运行测试

```bash
cd SpecForge-CLI
python -m unittest discover tests/ -v
```

### 🌍 兼容环境

| 环境 | 版本要求 |
|------|----------|
| Python | >= 3.8 |
| 操作系统 | Windows 10+ / macOS 10.15+ / Ubuntu 20.04+ |
| 终端 | 支持ANSI颜色的终端 |

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！请遵循以下流程：

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支：`git checkout -b feature/amazing-feature`
3. 💾 提交更改：`git commit -m 'feat: add amazing feature'`
4. 📤 推送分支：`git push origin feature/amazing-feature`
5. 🎉 提交Pull Request

### 📝 提交规范

遵循 Angular 提交规范：

- `feat:` 新增功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具链相关

详见 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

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
