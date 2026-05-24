## Why

将 Open WebUI 英文在线文档网站翻译为高水准的简体中文。当前文档网站的大部分文档内容均为英文，这给中文开发者及用户在阅读和理解上带来了较高的门槛。通过为所有核心文档提供完整、流畅且符合技术规范的简体中文翻译，能极大降低中文用户的上手成本，促进 Open WebUI 在中文社区的推广与落地。

## What Changes

- **核心文档全面翻译**：翻译 `docs` 目录下的所有英文 Markdown / MDX 文档，将中文翻译文件放置在 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 的相应目录结构中，并确保翻译内容通顺且符合中文习惯。在翻译时，对于无明确对应中文的专业名词（或在行业内已广泛使用英文表达的名词，如 RAG, Ollama, Pipelines, WebUI 等），必须保留其英文表达。
- **多语言机制配置与验证**：验证和调优 Docusaurus 的多语言配置（i18n），确保中英文版本能够通过路由和语言切换器流畅切换，且本地及编译后的生产环境完全避免 Page Not Found / 404 错误。
- **UI 及元数据文本翻译**：更新 `i18n/zh-Hans/` 下的 `code.json`、主题翻译等，确保导航栏、侧边栏和页脚等 UI 组件的中文翻译完整。

## Capabilities

### New Capabilities
- `translate-docs-to-chinese`: 对 `docs` 下的所有未翻译文件执行高水准的简体中文汉化重构，确保 100% 汉化覆盖，并支持 Docusaurus 双语平滑切换。

### Modified Capabilities

## Impact

- **文件新增与修改**：在 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 下新增和更新对应的中文 Markdown/MDX 文件。
- **项目配置文件**：可能微调 `docusaurus.config.ts` 中的 i18n 语言配置。
- **UI 翻译文件**：更新 `i18n/zh-Hans/code.json` 等本地化字典。
- **构建影响**：编译产物中将包含 `/zh-Hans/` 对应的中文路由页面，由于采用 Fallback 机制，未完全汉化的内容将回退显示英文，从而彻底避免编译或页面 404 问题。
