---
sidebar_position: 22
title: "You.com"
---

:::warning 警告

本教程为社区贡献内容，不属于 Open WebUI 官方团队维护的范畴。它仅作为如何针对您的特定使用场景自定义 Open WebUI 的演示。想要贡献？请查看 [贡献教程](https://docs.openwebui.com/contributing)。

:::

:::tip 提示

有关与 Web Search（网页搜索）相关的所有环境变量的完整列表（包括并发设置、结果数量等），请参阅 [环境配置文档](/reference/env-configuration#web-search)。

:::

:::tip 问题排查

网页搜索遇到问题？请查看 [网页搜索排查指南](/troubleshooting/web-search) 以获取有关代理配置、连接超时以及空内容等常见问题的解决方案。

:::

## You.com YDC Index API {#youcom-ydc-index-api}

[You.com](https://you.com/) 提供了 YDC Index API，这是一个网页搜索 API，返回包含标题、URL、描述和片段（snippets）的结构化搜索结果。

### 前置条件 {#prerequisites}

- 从 [You.com API](https://you.com/api) 获取 You.com API 密钥

### Docker Compose 设置 {#docker-compose-setup}

在您的 Open WebUI `docker-compose.yaml` 文件中添加以下环境变量：

```yaml
services:
  open-webui:
    environment:
      ENABLE_WEB_SEARCH: True
      WEB_SEARCH_ENGINE: "youcom"
      YOUCOM_API_KEY: "YOUR_API_KEY"
      WEB_SEARCH_RESULT_COUNT: 3
      WEB_SEARCH_CONCURRENT_REQUESTS: 10
```

### 管理员面板设置 {#admin-panel-setup}

1. 使用管理员账户登录 Open WebUI。
2. 导航至 **Admin Panel**（管理员面板）→ **Settings**（设置）→ **Web Search**（网页搜索）。
3. 开启 **Web Search** 开关。
4. 从 **Web Search Engine** 下拉菜单中选择 **youcom**。
5. 将您的 You.com API 密钥粘贴到 **You.com API Key** 字段中。
6. （可选）根据需要调整结果数量和并发设置。
