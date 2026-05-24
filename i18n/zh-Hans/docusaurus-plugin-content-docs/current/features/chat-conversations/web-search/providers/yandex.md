---
sidebar_position: 14
title: "Yandex"
---

:::warning

本教程为社区贡献，Open WebUI 团队不提供官方支持。它仅作为如何针对特定使用场景自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。

:::

:::tip

有关与 Web Search 相关的所有环境变量的完整列表（包括并发设置、结果数量等），请参考 [Environment Configuration 文档](/reference/env-configuration#web-search)。

:::

:::tip Troubleshooting

Web Search 遇到问题？请参考 [Web Search 问题排查指南](/troubleshooting/web-search)以获取代理配置、连接超时和空内容等常见问题的解决方案。

:::

## Yandex Search API {#yandex-search-api}

对 Yandex Web Search 的支持是通过 [Yandex Cloud Search API](https://yandex.cloud/en/docs/search-api/api-ref/WebSearch/search) 集成的。

### Docker Compose 设置 {#docker-compose-setup}

在您的 Open WebUI `docker-compose.yaml` 文件中添加以下环境变量：

```yaml
services:
  open-webui:
    environment:
      ENABLE_WEB_SEARCH: True
      WEB_SEARCH_ENGINE: "yandex"
      YANDEX_WEB_SEARCH_API_KEY: "YOUR_YANDEX_CLOUD_API_KEY"
      # 可选：覆盖默认搜索 URL
      # YANDEX_WEB_SEARCH_URL: "https://searchapi.api.cloud.yandex.net/v2/web/search"
      # 可选：自定义 Yandex Search API JSON 配置
      # YANDEX_WEB_SEARCH_CONFIG: '{"query": {"searchType": "SEARCH_TYPE_RU"}}'
```

### 配置选项 {#configuration-options}

*   **YANDEX_WEB_SEARCH_URL**：Yandex Search API 的终结点（endpoint）。默认值为 `https://searchapi.api.cloud.yandex.net/v2/web/search`。
*   **YANDEX_WEB_SEARCH_API_KEY**：您的 Yandex Cloud API 密钥。
*   **YANDEX_WEB_SEARCH_CONFIG**：用于自定义搜索请求的可选 JSON 字符串。这允许您设置 Yandex Search API 支持的任何参数。
