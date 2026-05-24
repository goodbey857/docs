---
sidebar_position: 9
title: "Mojeek"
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

## Mojeek Search API {#mojeek-search-api}

### 安装与配置 {#setup}

1. 请访问 [Mojeek 搜索 API 页面](https://www.mojeek.com/services/search/web-search-api/) 以获取 `API Key`。
2. 准备好 `API Key` 后，打开 `Open WebUI Admin panel`（管理面板），点击 `Settings`（设置）选项卡，然后点击 `Web Search`（网页搜索）。
3. 启用 `Web Search` 并将 `Web Search Engine` 设置为 `mojeek`。
4. 在 `Mojeek Search API Key` 框中填写您的 `API Key`。
5. 点击 `Save`（保存）。

### Docker Compose 设置 {#docker-compose-setup}

将以下环境变量添加到您的 Open WebUI `docker-compose.yaml` 文件中：

```yaml
services:
  open-webui:
    environment:
      ENABLE_WEB_SEARCH: True
      WEB_SEARCH_ENGINE: "mojeek"
      MOJEEK_SEARCH_API_KEY: "YOUR_MOJEEK_API_KEY"
      WEB_SEARCH_RESULT_COUNT: 3
      WEB_SEARCH_CONCURRENT_REQUESTS: 1
```
