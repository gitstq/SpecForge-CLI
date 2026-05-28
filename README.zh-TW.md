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
  <strong>輕量級終端規格驅動開發引擎</strong><br>
  <em>在AI編碼時代，先寫規格，再寫程式碼</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/🎯 規格驅動-核心理念-blue">
  <img src="https://img.shields.io/badge/📦 零依賴-開箱即用-green">
  <img src="https://img.shields.io/badge/🤖 AI適配-多平台-orange">
  <img src="https://img.shields.io/badge/🌐 多語言-中英雙語-purple">
</p>

---

## 🎉 專案介紹

**SpecForge-CLI** 是一款專為AI編碼時代打造的**輕量級終端規格驅動開發引擎**。在AI編碼助手（Claude、Cursor、Copilot等）日益普及的今天，「隨意讓AI寫程式碼」（Vibe Coding）已成為程式碼品質下降的主要元凶。

SpecForge-CLI 的核心理念是：**先定義「做什麼」和「為什麼做」，再讓AI決定「怎麼做」**。透過互動式精靈、多專案範本、智慧驗證引擎和AI Prompt生成器，協助開發者在編碼前撰寫結構化的規格說明文件，確保AI生成的程式碼符合需求、品質可控。

### 💡 靈感來源

受 GitHub 官方 [spec-kit](https://github.com/github/spec-kit) 專案的啟發，SpecForge-CLI 在其核心理念基礎上進行了全面差異化升級：

| 特性 | spec-kit | SpecForge-CLI |
|------|----------|---------------|
| 執行環境 | Node.js | Python（零依賴） |
| 互動方式 | 範本檔案 | 互動式TUI精靈 |
| 內建範本 | 有限 | 5+專案範本 |
| 規格驗證 | 無 | 10條規則智慧驗證 |
| AI適配 | 通用 | 5種AI工具專屬優化 |
| 版本追蹤 | 無 | 內建Diff引擎 |
| 匯出格式 | Markdown | Markdown/JSON/YAML/HTML |

---

## ✨ 核心特性

- 🧙 **互動式TUI精靈** — 6步引導式規格編寫體驗，支援預設值、驗證和回退導航
- 📋 **5+內建範本** — Web API、CLI工具、庫/SDK、微服務、全端應用，開箱即用
- ✅ **智慧驗證引擎** — 10條驗證規則，error/warning/info三級提示，確保規格完整性
- 📤 **多格式匯出** — 支援Markdown、JSON、YAML、HTML四種格式匯出
- 📊 **版本Diff追蹤** — 自動追蹤規格變更歷史，彩色終端差異對比
- 🤖 **AI Prompt生成** — 將規格一鍵轉換為適配Claude/Cursor/Copilot/Windsurf的優化Prompt
- 📦 **零外部依賴** — 純Python標準函式庫實作，pip install即可使用
- 🌐 **中英雙語** — 自動偵測系統語言，CLI輸出自適應切換
- 🎨 **彩色終端** — ANSI彩色輸出，支援自動偵測終端顏色能力
- 🧪 **74個單元測試** — 完整的測試覆蓋，確保程式碼品質

---

## 🚀 快速開始

### 📋 環境需求

- **Python** >= 3.8
- **作業系統**：Windows / macOS / Linux
- **無其他依賴** — 純Python標準函式庫

### 🔧 安裝

```bash
# 從PyPI安裝（推薦）
pip install specforge-cli

# 或從原始碼安裝
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install .
```

### ⚡ 快速使用

```bash
# 1. 在專案中初始化SpecForge
specforge init

# 2. 使用互動式精靈建立新規格
specforge new

# 3. 驗證規格完整性
specforge validate spec.json

# 4. 匯出為Markdown
specforge export spec.json -f markdown -o spec.md

# 5. 生成AI編碼Prompt
specforge export spec.json -f prompt --target claude

# 6. 查看規格變更
specforge diff spec_v1.json spec_v2.json

# 7. 列出所有可用範本
specforge template --list

# 8. 使用範本快速建立
specforge new --template web-api
```

---

## 📖 詳細使用指南

### 🧙 互動式精靈

執行 `specforge new` 啟動6步互動式精靈：

```
Step 1/6: 專案名稱
> My Awesome Project

Step 2/6: 專案描述（至少10個字元）
> A RESTful API service for managing user accounts

Step 3/6: 技術棧（逗號分隔）
> Python, FastAPI, PostgreSQL, Redis

Step 4/6: 新增功能模組（輸入名稱，留空結束）
> 使用者認證
> 資料管理
> API閘道
>

Step 5/6: 約束條件（輸入約束，留空結束）
> 回應時間 < 200ms
> 支援1000並發
>

Step 6/6: 驗收標準（輸入標準，留空結束）
> 所有API端點有完整測試
> 文件覆蓋率100%
>
```

### 📋 範本系統

SpecForge-CLI 內建5種專案範本：

| 範本 | 適用場景 | 預設模組 |
|------|----------|----------|
| `web-api` | RESTful API服務 | 認證、路由、資料模型、錯誤處理 |
| `cli-tool` | 命令列工具 | 參數解析、設定管理、日誌、幫助系統 |
| `library` | 庫/SDK開發 | 公共API、型別定義、錯誤處理、文件 |
| `microservice` | 微服務架構 | 服務發現、負載均衡、訊息佇列、健康檢查 |
| `fullstack` | 全端應用 | 前端、後端、資料庫、部署設定 |

```bash
# 查看所有範本
specforge template --list

# 使用範本建立規格
specforge new --template web-api

# 查看範本詳情
specforge template --show web-api
```

### ✅ 驗證引擎

驗證引擎包含10條規則，分為三個級別：

**🔴 Error（必須修復）**：
- 專案名稱不能為空
- 至少需要1個功能模組
- 專案描述至少10個字元

**🟡 Warning（建議修復）**：
- 未設定技術棧
- 未定義約束條件
- 未設定驗收標準
- 模組缺少優先級

**🔵 Info（優化建議）**：
- 建議新增版本號
- 建議設定作者資訊
- 建議新增專案標籤

```bash
# 驗證規格檔案
specforge validate spec.json

# 驗證並顯示詳細資訊
specforge validate spec.json --verbose
```

### 📤 匯出功能

```bash
# 匯出為Markdown
specforge export spec.json -f markdown -o spec.md

# 匯出為JSON
specforge export spec.json -f json -o spec.json

# 匯出為YAML
specforge export spec.json -f yaml -o spec.yaml

# 匯出為HTML（獨立可查看）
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
# 對比兩個規格版本
specforge diff spec_v1.json spec_v2.json

# 查看變更歷史
specforge diff --history
```

---

## 💡 設計思路與迭代規劃

### 🎯 設計理念

1. **規格優先（Spec-First）**：在AI編碼時代，結構化的規格文件是程式碼品質的基石
2. **零依賴原則**：使用純Python標準函式庫，降低使用門檻，確保跨平台相容
3. **漸進式工作流**：從簡單的範本選擇到完整的互動式編寫，滿足不同場景需求
4. **AI原生適配**：不是替代AI編碼工具，而是為AI編碼工具提供高品質的輸入

### 🔧 技術選型

- **Python標準函式庫**：argparse（CLI）、dataclasses（資料模型）、json（序列化）、unittest（測試）
- **無外部依賴**：避免版本衝突、安裝失敗等問題
- **ANSI顏色**：終端彩色輸出，提升使用者體驗

### 🗺️ 後續迭代計畫

- [ ] **v1.1**：新增 `specforge import` 指令，支援從現有專案逆向生成規格
- [ ] **v1.2**：整合更多AI工具Prompt範本（Devin、Augment等）
- [ ] **v1.3**：支援規格文件協作編輯（基於Git）
- [ ] **v2.0**：新增Web UI介面，支援團隊協作
- [ ] **v2.1**：整合CI/CD，自動驗證規格與程式碼的一致性

---

## 📦 打包與部署指南

### 📥 從原始碼安裝

```bash
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install .
```

### 🔨 開發模式安裝

```bash
git clone https://github.com/gitstq/SpecForge-CLI.git
cd SpecForge-CLI
pip install -e .
```

### 🧪 執行測試

```bash
cd SpecForge-CLI
python -m unittest discover tests/ -v
```

### 🌍 相容環境

| 環境 | 版本需求 |
|------|----------|
| Python | >= 3.8 |
| 作業系統 | Windows 10+ / macOS 10.15+ / Ubuntu 20.04+ |
| 終端 | 支援ANSI顏色的終端 |

---

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！請遵循以下流程：

1. 🍴 Fork 本儲存庫
2. 🌿 建立特性分支：`git checkout -b feature/amazing-feature`
3. 💾 提交變更：`git commit -m 'feat: add amazing feature'`
4. 📤 推送分支：`git push origin feature/amazing-feature`
5. 🎉 提交Pull Request

### 📝 提交規範

遵循 Angular 提交規範：

- `feat:` 新增功能
- `fix:` 修復問題
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具鏈相關

詳見 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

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
