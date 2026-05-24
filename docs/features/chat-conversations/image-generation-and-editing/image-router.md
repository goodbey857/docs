---
sidebar_position: 6
title: "Image Router"
---

:::warning
本教程由社区贡献，不受 Open WebUI 团队支持。它仅作为如何针对特定用例自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。
:::

Open WebUI 还支持通过 **Image Router API** 进行图像生成。Image Router 是一个[开源](https://github.com/DaWe35/image-router)图像生成代理，它将最流行的模型统一到一个单一的 API 中。

### 初始设置 {#initial-setup}

1. 从 Image Router 获取 [API key](https://imagerouter.io/api-keys)。

### 配置 Open WebUI {#configuring-open-webui}

1. 在 Open WebUI 中，导航至 **Admin Panel** > **Settings** > **Images** 菜单。
2. 将 `Image Generation Engine` 字段设置为 `Open AI`（Image Router 使用与 OpenAI 相同的语法）。
3. 将 API 端点 URL 更改为 `https://api.imagerouter.io/v1/openai`。
4. 输入您的 Image Router API key。
5. 输入您希望使用的模型。请勿使用下拉菜单选择模型，而是手动输入模型名称。欲了解更多信息，请[查看所有模型](https://imagerouter.io/models)。

![在 Open AI 处于选中状态，且 API 端点 URL、API key 和模型字段均已高亮显示以进行 Image Router 配置的 Open WebUI 图像设置页面截图。](/images/image-generation-and-editing/image-router-settings.png)
