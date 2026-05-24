---
sidebar_position: 2
title: "Bing"
---

:::warning

本教程为社区贡献，不属于 Open WebUI 团队的官方支持范围。它仅用于演示如何针对特定用例自定义 Open WebUI。想要贡献？请查看贡献教程。

:::

:::tip

有关与 Web Search 相关的所有环境变量的完整列表（包括并发设置、结果数量等），请参阅 [Environment Configuration 环境变量配置文档](/reference/env-configuration#web-search)。

:::

:::tip 故障排除

在网页搜索时遇到问题？请参阅 [Web Search Troubleshooting Guide 网页搜索故障排除指南](/troubleshooting/web-search) 以获取常见问题的解决方案，例如代理配置、连接超时和空内容。

:::

:::warning

Bing Search API 将于 2025 年 8 月 11 日正式退役。不支持新的部署。

:::

## Bing API {#bing-api}

### 安装与配置 {#setup}

1. 导航至 [AzurePortal](https://portal.azure.com/#create/Microsoft.BingSearch) 并创建一个新资源。创建完成后，您将被重定向到资源概览页面。从那里选择 "manage keys"（管理密钥）。 ![管理密钥](/img/docs/img_docs_5dfab6a0_dd2a3c67-d6a7-4198-ba54-67a3c8.png)
2. 在密钥管理页面上，找到 Key1 或 Key2 并复制您需要的密钥。
3. 打开 Open WebUI 管理面板（Admin Panel），切换到 **Settings**（设置）选项卡，然后选择 **Web Search**（网页搜索）。
4. 启用 **Web Search** 选项并将 **Web Search Engine**（网页搜索引擎）设置为 `bing`。
5. 在 `SearchApi API Key` 框中填写您在第 2 步中从 [AzurePortal](https://portal.azure.com/#create/Microsoft.BingSearch) 控制面板中复制的 `API key`。
6. 点击 `Save`（保存）。
