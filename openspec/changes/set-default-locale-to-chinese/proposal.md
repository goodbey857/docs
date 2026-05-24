## Why

为 Open WebUI 中文文档站点提供更好的中国本地化用户体验。目前站点的默认语言（defaultLocale）为英文（en），国内用户直接访问根路径时展示的是英文页面，必须手动通过右上角切换至中文。将默认语言置为简体中文（zh-Hans），可以让用户在直接访问根路径时直接呈现高质量的中文文档内容，同时也完全保留无缝切换至英文的能力。

## What Changes

1. **修改 Docusaurus 配置**：
   - 修改 `docusaurus.config.ts` 中的 `i18n` 属性，将 `defaultLocale` 从 `"en"` 修改为 `"zh-Hans"`。
   - 保持中英文双语支持，并确保 Locale 切换下拉菜单能正常进行路由跳转。
2. **互换文档目录**：
   - 将主目录 `docs/` 下现有的英文 Markdown/MDX 文档和所有子目录，完整迁移至 `i18n/en/docusaurus-plugin-content-docs/current/` 目录。
   - 将 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 下现有的中文翻译 Markdown/MDX 文档和所有子目录，完整迁移至主目录 `docs/` 目录下。
   - 清理并删除已无用且容易混淆的 `i18n/zh-Hans/docusaurus-plugin-content-docs` 目录。

## Capabilities

### New Capabilities
- 无

### Modified Capabilities
<!-- Existing capabilities whose REQUIREMENTS are changing (not just implementation).
     Only list here if spec-level behavior changes. Each needs a delta spec file.
     Use existing spec names from openspec/specs/. Leave empty if no requirement changes. -->
- `chinese-localization`: 将默认语言从 en 修改为 zh-Hans，互换中英文文档目录。


## Impact

- **路由与访问变化**：
  - 默认根路由 `/` 变更为简体中文页面。
  - 英文页面路由变为以 `/en/` 为前缀（如 `/en/getting-started`）。
- **静态资源及本地构建**：
  - 需要确保本地 Docusaurus 打包与测试无报错。
  - 需要确保多语言切换下拉菜单的链接正常跳转，避免出现 404 页面。
