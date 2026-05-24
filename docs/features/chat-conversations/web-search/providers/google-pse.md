---
sidebar_position: 6
title: "Google PSE"
---

:::warning

**不再支持新的 Google PSE 项目。** Google 已将旧版 JSON API 限制为仅向现有客户提供。尝试使用 Google PSE 的新用户将收到 `403 Forbidden` 错误。

:::

:::warning

本教程为社区贡献，不属于 Open WebUI 团队的官方支持范围。它仅用于演示如何针对特定用例自定义 Open WebUI。想要贡献？请查看贡献教程。

:::

:::tip

有关与 Web Search 相关的所有环境变量的完整列表（包括并发设置、结果数量等），请参阅 [Environment Configuration 环境变量配置文档](/reference/env-configuration#web-search)。

:::

:::tip 故障排除

在网页搜索时遇到问题？请参阅 [Web Search Troubleshooting Guide 网页搜索故障排除指南](/troubleshooting/web-search) 以获取常见问题的解决方案，例如代理配置、连接超时和空内容。

:::

## Google PSE API {#google-pse-api}

### 安装与配置 {#setup}

1. 访问 Google Developers，使用可编程搜索引擎 [Programmable Search Engine](https://developers.google.com/custom-search)，登录或创建账号。
2. 前往 [控制面板 (control panel)](https://programmablesearchengine.google.com/controlpanel/all) 并点击 `Add`（添加）按钮。
3. 输入搜索引擎名称，根据您的需求设置其他属性，通过人机身份验证后点击 `Create`（创建）按钮。
4. 生成 `API Key` 并获取 `Search Engine ID`（搜索引擎 ID）。（该信息在引擎创建后可用）
5. 准备好 `API Key` 和 `Search Engine ID` 后，打开 `Open WebUI Admin panel`（管理面板），点击 `Settings`（设置）选项卡，然后点击 `Web Search`（网页搜索）。
6. 启用 `Web Search` 并将 `Web Search Engine` 设置为 `google_pse`。
7. 在 `Google PSE API Key` 框中填写 `API Key`，并在 `Google PSE Engine Id` 框中填写 `Search Engine ID`（对应第 4 步）。
8. 点击 `Save`（保存）。

![Open WebUI Admin panel](/images/tutorial_google_pse1.png)

#### 提示 {#note}

您必须在提示词输入框中，使用加号（`+`）按钮启用 `Web Search`。
开始搜索网页吧！ ;-)

![enable Web search](/images/tutorial_google_pse2.png)
