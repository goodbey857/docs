---
sidebar_position: 7
title: "Lumenfall"
---

:::warning
本教程由社区贡献，不受 Open WebUI 团队支持。它仅作为如何针对特定用例自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。
:::

Open WebUI 还支持通过 [Lumenfall](https://lumenfall.ai) 进行图像生成，这是一个 AI 媒体网关，可将许多不同提供商上的所有流行图像模型统一到一个兼容 OpenAI 的 API 中。该平台提供免费模型。

### 初始设置 {#initial-setup}

1. 在 [lumenfall.ai](https://lumenfall.ai) 创建一个免费账号。
2. 从您的[控制面板](https://lumenfall.ai/app/api_keys)生成一个 API key。

### 配置图像生成 {#configuring-image-generation}

1. 在 Open WebUI 中，导航至 **Admin Panel** > **Settings** > **Images** 菜单。
2. 将 `Image Generation Engine` 字段设置为 `Open AI`（Lumenfall 使用与 OpenAI 相同的语法）。
3. 将 API 端点 URL 更改为 `https://api.lumenfall.ai/openai/v1`。
4. 输入您的 Lumenfall API key。
5. API 版本可以留空。
6. 输入您希望使用的模型。例如：`gemini-3-pro-image`、`gpt-image-1.5` 或 `flux.2-max`。在 [lumenfall.ai/models](https://lumenfall.ai/models) 查看所有可用模型。
7. 设置图像尺寸（例如 `1024x1024`）。支持的尺寸取决于具体模型 —— 如果不确定，`1024x1024` 适用于大多数模型。

![配置了 Lumenfall 的 Open WebUI 图像设置页面截图。](/images/image-generation-and-editing/lumenfall-settings.png)

### 配置图像编辑 {#configuring-image-editing}

Lumenfall 也支持通过同一个 API 进行图像编辑：

1. 在同一个 **Images** 设置页面中，滚动至 **Edit Image** 部分。
2. 将 **Image Edit** 切换为开启状态（on）。
3. 将 `Image Edit Engine` 设置为 `Open AI`。
4. 输入相同的 API 端点 URL：`https://api.lumenfall.ai/openai/v1`。
5. 输入您的 Lumenfall API key。
6. 选择支持编辑的模型（例如 `gpt-image-1.5`）。

欲了解更多详情，请参阅 [Lumenfall 文档](https://docs.lumenfall.ai/integrations/openwebui)。
