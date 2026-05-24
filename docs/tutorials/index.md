---
sidebar_position: 0
title: "教程"
keywords: [open-webui 使用文档, open-webui 教程, open-webui 实战指南, open-webui tutorials, open-webui 中文文档]
description: Open WebUI 官方使用教程与实战配置指南。包含各类大模型整合、单点登录 SSO 配置、社区最佳实践及日常系统维护，助力您高效打造个人或企业的私有 AI 工作空间。
---

# 🎓 教程

**由 Open WebUI 社区贡献的实际场景分步指南。**

这些教程逐步介绍了具体任务——连接身份提供商、集成开发工具、管理部署等。每份指南都涵盖了您可以从头到尾遵循的实际场景。

:::tip 我应该从哪里开始？
如果您正在寻找**初始设置**，请参阅[开始使用](/getting-started)。有关**功能文档**，请参阅[功能](/features)。教程适用于您已经运行了 Open WebUI 并希望**用它做更多事情**的情况。
:::

---

## 身份认证与 SSO {#authentication--sso}

配置单点登录、LDAP 和身份联合。

| 教程 | 您将实现的目标 | 详情 |
|----------|-------------------|---------|
| [Okta SSO (OIDC)](/tutorials/auth-sso/okta-oidc-sso) | 使用 Okta 实现单点登录，可选群组同步和 MFA | 👤 管理员 · ⏱️ 30 分钟 |
| [Azure AD LDAP](/tutorials/auth-sso/azure-ad-ds-ldap) | 针对 Azure AD Domain Services 的安全 LDAP 身份验证 | 👤 管理员 · ⏱️ 45 分钟 |
| [双 OAuth 设置](/tutorials/auth-sso/dual-oauth-configuration) | 同时运行 Microsoft 和 Google OAuth | 👤 管理员 · ⏱️ 15 分钟 |
| [Entra ID 群组名称同步](/tutorials/auth-sso/entra-group-name-sync) | 来自 Microsoft Entra 的人类可读群组名称 | 👤 管理员 · ⏱️ 30 分钟 |
| [Tailscale](/tutorials/auth-sso/tailscale) | 通过 Tailscale Serve 实现 HTTPS 和 SSO，以及 Funnel 隧道 | 👤 管理员 · ⏱️ 20 分钟 |

[浏览所有身份认证与 SSO 教程 →](/tutorials/auth-sso)

---

## 集成 {#integrations}

将 Open WebUI 连接到 LLM 提供商、监控平台、开发人员工具和外部服务。

| 教程 | 您将实现的目标 | 详情 |
|----------|-------------------|---------|
| [Azure OpenAI (Entra ID)](/tutorials/integrations/llm-providers/azure-openai) | 到 Azure OpenAI 的无密钥身份验证 | 👤 管理员 · ⏱️ 30–60 分钟 |
| [DeepSeek R1 Dynamic](/tutorials/integrations/llm-providers/deepseekr1-dynamic) | 通过 llama.cpp 运行完整的 671B DeepSeek-R1 | 👤 开发者 · ⏱️ 45 分钟 |
| [Intel GPU (IPEX-LLM)](/tutorials/integrations/llm-providers/ipex_llm) | 在 Intel GPU 上加速 Ollama | 👤 开发者 · ⏱️ 20 分钟 |
| [Helicone](/tutorials/integrations/monitoring/helicone) | 监控 LLM API 调用、成本和延迟 | 👤 管理员 · ⏱️ 15 分钟 |
| [Langfuse](/tutorials/integrations/monitoring/langfuse) | 追踪 LLM 使用情况并评估提示词质量 | 👤 管理员 · ⏱️ 20 分钟 · ⚠️ 已过时 |
| [Continue.dev](/tutorials/integrations/dev-tools/continue-dev) | 将 Open WebUI 用作 VS Code 后端 | 👤 开发者 · ⏱️ 15 分钟 |
| [Jupyter Notebooks](/tutorials/integrations/dev-tools/jupyter) | 集成 Jupyter 的代码解释器 | 👤 开发者 · ⏱️ 20 分钟 |
| [iTerm2](/tutorials/integrations/dev-tools/iterm2) | 从您的 macOS 终端查询模型 | 👤 开发者 · ⏱️ 10 分钟 |
| [Firefox Sidebar](/tutorials/integrations/dev-tools/firefox-sidebar) | 在 Firefox 的 AI 侧边栏中固定 Open WebUI | 👤 用户 · ⏱️ 5 分钟 |
| [Browser Search Engine](/tutorials/integrations/dev-tools/browser-search-engine) | 将 Open WebUI 添加为浏览器搜索引擎 | 👤 用户 · ⏱️ 5 分钟 |
| [Notion (MCP)](/tutorials/integrations/mcp-notion) | 通过 Model Context Protocol 连接 Notion | 👤 用户 · ⏱️ 5 分钟 |
| [OneDrive & SharePoint](/tutorials/integrations/onedrive-sharepoint) | 将 Microsoft 365 文档拉取到 Open WebUI 中 | 👤 管理员 · ⏱️ 30 分钟 |
| [LibreTranslate](/tutorials/integrations/libre-translate) | 添加自托管翻译功能 | 👤 管理员 · ⏱️ 15 分钟 |

[浏览所有集成教程 →](/tutorials/integrations)

---

## 维护 {#maintenance}

保持您的部署健康——备份、存储、离线模式和数据库管理。

| 教程 | 您将实现的目标 | 详情 |
|----------|-------------------|---------|
| [备份](/tutorials/maintenance/backups) | 备份和恢复所有 Open WebUI 数据 | 👤 管理员 · ⏱️ 15 分钟 |
| [数据库管理](/tutorials/maintenance/database) | 管理、迁移和排查数据库故障 | 👤 管理员 · ⏱️ 20 分钟 |
| [离线模式](/tutorials/maintenance/offline-mode) | 在没有互联网访问的情况下运行 Open WebUI | 👤 管理员 · ⏱️ 30 分钟 |
| [S3 存储](/tutorials/maintenance/s3-storage) | 将上传的文件存储在兼容 S3 的对象存储中 | 👤 管理员 · ⏱️ 20 分钟 |

[浏览所有维护教程 →](/tutorials/maintenance)

---

## 更多 {#more}

| 页面 | 描述 |
|------|------------|
| [贡献文档](/tutorials/contributing-tutorial) | 设置 fork、起草教程并提交 PR 到 docs 仓库 |
| [社区指南和视频 →](/tutorials/community) | 来自社区的部署教程、评测和演练 |
