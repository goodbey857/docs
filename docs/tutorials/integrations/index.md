---
sidebar_position: 0
title: "集成"
---

# 🔌 集成教程

**将 Open WebUI 连接至 LLM 提供商、开发者工具、监控平台以及外部服务。**

这些由社区贡献的指南涵盖了具体的集成场景，并提供了分步说明。关于身份验证与 SSO 集成，请参阅 [身份验证与 SSO](../auth-sso)。

---

### LLM Providers {#llm-providers}

| 教程 | 你将实现的目标 | 详情 |
|----------|-------------------|---------|
| [Azure OpenAI (Entra ID)](./llm-providers/azure-openai) | 通过 Entra ID 实现对 Azure OpenAI 的无密钥身份验证 | 👤 Admin · ⏱️ 30–60 分钟 |
| [DeepSeek R1 Dynamic](./llm-providers/deepseekr1-dynamic) | 通过 llama.cpp 运行完整的 671B DeepSeek-R1 模型 | 👤 Developer · ⏱️ 45 分钟 |
| [Intel GPU (IPEX-LLM)](./llm-providers/ipex_llm) | 在 Intel GPU 上使用 IPEX-LLM 加速 Ollama | 👤 Developer · ⏱️ 20 分钟 |

---

### Monitoring & Observability {#monitoring-observability}

| 教程 | 你将实现的目标 | 详情 |
|----------|-------------------|---------|
| [Helicone](./monitoring/helicone) | 记录并监控 LLM API 调用、成本和延迟 | 👤 Admin · ⏱️ 15 分钟 |
| [Langfuse](./monitoring/langfuse) | 追踪 LLM 使用情况并评估提示词质量 | 👤 Admin · ⏱️ 20 分钟 · ⚠️ 已过时 |

---

### Developer Tools {#developer-tools}

| 教程 | 你将实现的目标 | 详情 |
|----------|-------------------|---------|
| [Continue.dev](./dev-tools/continue-dev) | 使用 Open WebUI 作为 VS Code 插件 Continue 的后端 | 👤 Developer · ⏱️ 15 分钟 |
| [Jupyter Notebooks](./dev-tools/jupyter) | 通过 Open WebUI 的代码解释器运行代码并创建笔记本 | 👤 Developer · ⏱️ 20 分钟 |
| [iTerm2](./dev-tools/iterm2) | 从 macOS 终端查询 Open WebUI 模型 | 👤 Developer · ⏱️ 10 分钟 |
| [Firefox Sidebar](./dev-tools/firefox-sidebar) | 将 Open WebUI 固定在 Firefox 内置的 AI 侧边栏中 | 👤 User · ⏱️ 5 分钟 |
| [Browser Search Engine](./dev-tools/browser-search-engine) | 将 Open WebUI 添加为自定义浏览器搜索引擎 | 👤 User · ⏱️ 5 分钟 |

---

### External Services {#external-services}

| 教程 | 你将实现的目标 | 详情 |
|----------|-------------------|---------|
| [Notion (MCP)](./mcp-notion) | 通过 Model Context Protocol 连接 Notion | 👤 User · ⏱️ 5 分钟 |
| [OneDrive & SharePoint](./onedrive-sharepoint) | 将 Microsoft 365 文档导入 Open WebUI | 👤 Admin · ⏱️ 30 分钟 |
| [LibreTranslate](./libre-translate) | 添加自托管的翻译功能 | 👤 Admin · ⏱️ 15 分钟 |
