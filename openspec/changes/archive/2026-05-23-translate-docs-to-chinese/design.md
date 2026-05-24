## Context

目前项目是一个基于 Docusaurus (v3) 的文档网站，目前仅支持英文。
我们需要实现地道的中文本地化，且保持未来的可扩展性和与上游英文文档同步的便利性。

## Goals / Non-Goals

**Goals:**
- 在 `docusaurus.config.ts` 中配置启用 `zh-Hans` 和 `en`。
- 将 `zh-Hans` 设为默认显示语言，英文为次要语言，提供 Locale 切换菜单。
- 翻译主页内容、导航栏、页脚等 UI 交互词条。
- 将主要的、高频使用的英文文档（如 `getting-started`、`faq` 等）翻译为高质量中文。
- 制定中文翻译规范，保留关键的技术英文专有名词（如 Ollama, Docker, RAG 等）。

**Non-Goals:**
- 将全部边缘、过时或非核心的英文文档都进行 100% 翻译（优先保证核心链路，其他由 Docusaurus 的 fallback 机制自动显示为英文原版）。
- 修改 Docusaurus 内部的主题渲染逻辑。

## Decisions

### 1. 采用 `zh-Hans` 翻译存储于 `i18n` 目录的设计
- **方案 A (直接替换docs)**：将默认 Locale 设为 `zh-Hans`，直接将 `docs/` 下的英文文档重写为中文，不保留英文原文。
  - *缺点*：破坏了多语言的可能性；未来如果想回看英文或同步官方最新英文改动将非常困难。
- **方案 B (以 en 为 base，zh-Hans 存放在 i18n/zh-Hans)**：配置 `defaultLocale: "zh-Hans"`，让 `zh-Hans` 成为首页进入的语言，但 `docs/` 目录保留原始英文。中文翻译放置在 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 下。
  - *优点*：非常标准且优雅。Docusaurus 支持 fallback 机制：若中文译本某文件不存在，会自动渲染 `docs/` 下的对应英文文件，避免网站死链。同时极易对比中英文改动。
  - *决策*：**采用方案 B**。

### 2. Docusaurus 配置修改详情
- 在 `docusaurus.config.ts` 的 `i18n` 块增加配置：
  ```typescript
  i18n: {
    defaultLocale: "zh-Hans",
    locales: ["zh-Hans", "en"],
    localeConfigs: {
      "zh-Hans": {
        label: "简体中文",
      },
      en: {
        label: "English",
      },
    },
  }
  ```
- 在 `themeConfig.navbar.items` 中加入语言切换下拉框：
  ```typescript
  {
    type: "localeDropdown",
    position: "right",
  }
  ```

### 3. UI 元素文本和配置翻译
- 使用 Docusaurus 官方命令行提取 UI 翻译词条：
  ```bash
  npm run write-translations -- --locale zh-Hans
  ```
- 编辑生成的 `i18n/zh-Hans/code.json`，翻译主页的 React 文本、按钮文本。
- 编辑 `i18n/zh-Hans/docusaurus-theme-classic/navbar.json` 翻译导航菜单。

### 4. 翻译词汇对照规范
- 保留英文原词：`Ollama`, `Docker`, `RAG`, `Pipelines`, `WebUI`, `API`, `Python`, `Docker Compose`, `Git`, `SQL`, `JSON`, `YAML`。
- 专业名词地道翻译：
  - `Getting Started` -> 快速开始 / 安装入门
  - `Features` -> 功能特性
  - `Troubleshooting` -> 故障排除 / 常见问题排查
  - `Sponsorship` -> 赞助支持
  - `Enterprise` -> 企业版
  - `Community` -> 社区

## Risks / Trade-offs

- **[Risk] 中文路径和 Markdown 内部锚点跳转失效**
  - *Mitigation*：对中文翻译文件和源英文文件使用完全相同的文件路径和文件名，并尽量保留英文 markdown 标题中通过 `{#anchor-id}` 显式定义的锚点 ID，使跳转保持一致。
- **[Risk] 构建报错 (Broken Links)**
  - *Mitigation*：在翻译链接时，确保本地内部链接以相对于 `/` 的路径（如 `[常见问题](/faq)`）进行链接，并在本地使用 `npm run build` 进行严苛的构建验证，遇到 broken link 及时修复。
