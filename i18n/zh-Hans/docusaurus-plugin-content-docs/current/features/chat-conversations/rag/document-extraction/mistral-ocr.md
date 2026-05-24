---
sidebar_position: 4
title: "Mistral OCR"
---

:::warning

本教程由社区贡献，不受 Open WebUI 团队支持。它仅作为如何针对特定用例自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。

:::

## 👁️ Mistral OCR {#mistral-ocr}

本篇文档提供了将 Mistral OCR 与 Open WebUI 集成的逐步指南。Mistral OCR 是一个光学字符识别库，旨在将各种基于图像的文件格式（包括扫描版 PDF、图像和手写文档）中的文本提取为结构化数据（例如 JSON 或纯文本）。凭借对多语言文本识别、版面分析和手写体解读的先进支持，Mistral OCR 通过一个强大且可自定义的接口，简化了面向搜索、摘要和数据提取等 AI 应用的文档数字化和处理过程。

## 前提条件 {#prerequisites}

- Open WebUI 实例
- Mistral AI 账号

# 集成步骤

### 步骤 1：注册或登录 Mistral AI 控制台 {#step-1-sign-up-or-login-to-mistral-ai-console}

- 前往 `https://console.mistral.ai`。
- 按照流程中的提示进行操作。
- 授权成功后，您将进入控制台主页 (Console Home)。

### 步骤 2：生成 API key {#step-2-generate-an-api-key}

- 转到 `API Keys` 或 `https://console.mistral.ai/api-keys`。
- 创建一个新密钥，并务必将其复制保存。

### 步骤 3：配置 Open WebUI 以使用 Mistral OCR {#step-3-configure-open-webui-to-use-mistral-ocr}

- 登录您的 Open WebUI 实例。
- 导航至 `Admin Panel` 设置菜单。
- 点击 `Settings`（设置）。
- 点击 `Documents`（文档）选项卡。
- 将 `Default`（默认）内容提取引擎下拉菜单更改为 `Mistral OCR`。
- 在对应字段中粘贴您的 API Key。
- 保存 Admin Panel 设置。

## 验证 Mistral OCR {#verifying-mistral-ocr}

若要验证 Mistral OCR 脚本是否运行正常，请参阅 `https://docs.mistral.ai/capabilities/document/`。

### 结论 {#conclusion}

将 Mistral OCR 与 Open WebUI 集成是增强文档处理和内容提取能力的一种简单且有效的方法。通过遵循本指南中的步骤，您可以将 Mistral OCR 设置为默认的提取引擎，并充分利用其先进的文本识别功能。配置完成后，Mistral OCR 将支持强大的多语言文档解析以及各种格式，从而增强 Open WebUI 中基于 AI 的文档分析能力。
