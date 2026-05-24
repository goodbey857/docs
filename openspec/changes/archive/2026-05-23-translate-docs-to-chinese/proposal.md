## Why

目前 Open WebUI 的官方在线文档网站完全是英文的。为了让广大的中文社区用户（包括开发者、部署运维人员以及普通用户）能够更无门槛地学习、部署和使用 Open WebUI，需要将网站内容本地化为地道、流畅的中文。翻译时对于无明确对应的中文专业名词，将保留其英文表达（例如 Ollama, Docker, RAG, Pipelines, WebUI 等），确保专业性和准确性。

## What Changes

- **i18n 多语言配置框架**：在 `docusaurus.config.ts` 中配置 Docusaurus 的国际化（i18n）系统，将 `zh-Hans`（简体中文）引入并设为默认语言或可选语言，增加顶部导航栏的语言切换下拉菜单（Locale Dropdown）。
- **文档内容翻译（Docs）**：对 `docs/` 下的核心及常用 Markdown/MDX 文档进行系统化的中文翻译。包括 `getting-started`（快速入门）、`faq`（常见问题）、`features`（功能特性）等核心板块。
- **页面与配置文本翻译**：翻译主页、导航栏（Navbar）、页脚（Footer）中的所有英文文本，创建或完善 `i18n/zh-Hans/` 目录下的翻译配置文件（如 `code.json`）。

## Capabilities

### New Capabilities
- `chinese-localization`: 实现 Open WebUI 官方文档的中文本地化，包含 Docusaurus i18n 多语言系统框架搭建、Locale 切换器、以及主页和核心文档的中文翻译。

### Modified Capabilities
<!-- 留空，因为没有现有 capability 需要修改其 requirement -->

## Impact

- **项目配置**：修改 `docusaurus.config.ts` 以启用 `zh-Hans` locale。
- **新增目录结构**：创建 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 及其他国际化所必需的路径。
- **翻译覆盖范围**：影响 `docs/` 下的源 markdown 文档在中文 locale 下的呈现。
