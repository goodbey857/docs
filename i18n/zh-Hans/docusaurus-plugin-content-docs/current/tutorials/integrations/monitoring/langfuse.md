---
sidebar_position: 20
title: "Langfuse ⚠️"
---

:::warning

本教程为社区贡献，Open WebUI 团队不提供官方支持。它仅作为如何针对特定用例自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。

:::

:::danger

本教程已被报告为**已过时** / 陈旧。
它可能在较新版本的 Open WebUI 或 Langfuse 中无法正常工作。

欢迎通过提交 PR 来使其重新保持最新：[https://github.com/open-webui/docs](https://github.com/open-webui/docs)

:::

## Langfuse 与 Open WebUI 集成 {#langfuse-integration-with-open-webui}

[Langfuse](https://langfuse.com/)（[GitHub](https://github.com/langfuse/langfuse)）为 Open WebUI 提供开源的可观测性与评估。通过启用 Langfuse 集成，您可以使用 Langfuse 追踪您的应用数据，以开发、监控和改进 Open WebUI 的使用，包括：

- 应用程序 [Traces](https://langfuse.com/docs/tracing)
- 使用模式
- 按用户和模型划分的成本数据
- 重放会话以调试问题
- [评估（Evaluations）](https://langfuse.com/docs/scores/overview)

## 如何将 Langfuse 与 Open WebUI 集成 {#how-to-integrate-langfuse-with-open-webui}

![Langfuse Integration](/img/docs/img_docs_efba40cc_openwebui-integration.gif)
*Langfuse 集成步骤*

Open WebUI 中的 [Pipelines](https://github.com/open-webui/pipelines/) 是一个与 UI 无关的 OpenAI API 插件框架。它允许注入插件，拦截、处理并将用户 Prompt 转发给最终的 LLM，从而增强对 Prompt 处理的控制和自定义。

要使用 Langfuse 追踪您的应用数据，您可以使用 [Langfuse Pipeline](https://github.com/open-webui/pipelines/blob/039f9c54f8e9f9bcbabde02c2c853e80d25c79e4/examples/filters/langfuse_v3_filter_pipeline.py)，它能够实现对消息交互的实时监控和分析。

## 快速入门指南 {#quick-start-guide}

### 步骤 1：设置 Open WebUI {#step-1-setup-open-webui}

确保 Open WebUI 正在运行。如需了解详情，请查看 [Open WebUI 文档](https://docs.openwebui.com/)。

### 步骤 2：设置 Pipelines {#step-2-set-up-pipelines}

使用 Docker 启动 [Pipelines](https://github.com/open-webui/pipelines/)。使用以下命令启动 Pipelines：

```bash
docker run -p 9099:9099 --add-host=host.docker.internal:host-gateway -v pipelines:/app/pipelines --name pipelines --restart always ghcr.io/open-webui/pipelines:main
```

### 步骤 3：将 Open WebUI 连接到 Pipelines {#step-3-connecting-open-webui-with-pipelines}

在*管理员设置*（Admin Settings）中，新建并保存一个 OpenAI API 类型的连接，填写以下详细信息：

- **URL:** `http://host.docker.internal:9099`（这是之前启动的 Docker 容器运行的地方）。
- **密码:** 0p3n-w3bu!（标准密码）

![Open WebUI Settings](/img/docs/img_docs_d1d7a5bd_openwebui-setup-settings.png)

### 步骤 4：添加 Langfuse 过滤器 Pipeline {#step-4-adding-the-langfuse-filter-pipeline}

接下来，导航至*管理员设置*（Admin Settings）-> *Pipelines* 并添加 Langfuse Filter Pipeline。指定 Pipelines 正在监听 `http://host.docker.internal:9099`（如前配置），并通过 *Install from Github URL*（从 Github URL 安装）选项安装 [Langfuse Filter Pipeline](https://github.com/open-webui/pipelines/blob/039f9c54f8e9f9bcbabde02c2c853e80d25c79e4/examples/filters/langfuse_v3_filter_pipeline.py)，输入以下 URL：

```txt
https://github.com/open-webui/pipelines/blob/main/examples/filters/langfuse_v3_filter_pipeline.py
```

现在，在下方添加您的 Langfuse API 密钥。如果您尚未注册 Langfuse，可以通过[在此处](https://cloud.langfuse.com)创建账户来获取您的 API 密钥。

![Open WebUI add Langfuse Pipeline](https://langfuse.com//images/docs/openwebui-add-pipeline.png)

:::note

***注意：** 如果要在启用流式传输（Streaming）时捕获 OpenAI 模型的用量（Token 计数），您必须导航到 Open WebUI 中的模型设置，并在 *Capabilities*（能力）下方勾选 “Usage” [复选框](https://github.com/open-webui/open-webui/discussions/5770#discussioncomment-10778586)。*

:::

### 步骤 5：在 Langfuse 中查看您的 Traces {#step-5-see-your-traces-in-langfuse}

您现在可以与您的 Open WebUI 应用进行交互，并在 Langfuse 中查看 Traces。

Langfuse UI 中的 [Trace 示例](https://cloud.langfuse.com/project/cloramnkj0002jz088vzn1ja4/traces/904a8c1f-4974-4f8f-8a2f-129ae78d99c5?observation=fe5b127b-e71c-45ab-8ee5-439d4c0edc28)：

![Open WebUI Example Trace in Langfuse](/img/docs/img_docs_1fc17877_openwebui-example-trace.png)

## 了解更多 {#learn-more}

有关 Open WebUI Pipelines的全面指南，请访问 [此帖子](https://ikasten.io/2024/06/03/getting-started-with-openwebui-pipelines/)。
