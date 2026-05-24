# chinese-localization Specification

## Purpose
TBD - created by archiving change translate-docs-to-chinese. Update Purpose after archive.
## Requirements
### Requirement: i18n 多语言框架配置
系统 MUST 通过 Docusaurus 配置支持简体中文（zh-Hans）和英文（en）双语展示，且将 `zh-Hans` 作为默认的 `defaultLocale` 语言。同时，在页面右上角的导航栏中，必须存在一个能够顺畅切换中英文的 Locale 选择下拉菜单。

#### Scenario: 默认展示中文页面且支持切换
- **WHEN** 用户首次访问在线文档网站的根地址
- **THEN** 系统 SHALL 默认渲染简体中文版页面，并在右上角导航栏中显示 Locale 选择下拉菜单，允许用户一键切换至 English 语言。

### Requirement: UI 通用组件文本翻译
系统 MUST 提供包含顶部导航栏、底部页脚、以及搜索框、右侧文档大纲（TOC）等通用 UI 元素的中文翻译。未翻译的组件必须在构建时通过备用机制或占位处理，不得出现 UI 崩溃或死链。

#### Scenario: 访问主页查看中文 UI 文本
- **WHEN** 用户在中文 locale 下访问网站主页
- **THEN** 顶部的菜单项（例如 Blog 翻译为“博客”）、底部的页脚链接分类（Docs, Community, More）以及版权声明 SHALL 全部以流畅的简体中文呈现。

### Requirement: 核心文档内容地道翻译
系统 MUST 将 `docs/` 下的核心 Markdown/MDX 文档内容完整且地道地翻译为中文。翻译需要保留无明确中文对应的专业名词（如 Ollama, Docker, RAG, WebUI, Python 等），对于复杂的英文技术术语，应在括号中附加英文原词。

#### Scenario: 用户阅读快速开始文档
- **WHEN** 用户在中文 locale 下访问“快速开始”页面（getting-started）
- **THEN** 页面中的指令、描述以及提示说明 SHALL 全部展示为符合中文阅读习惯的专业表述，而如 Docker run、Ollama 等命令行指令及专有名词 SHALL 保持英文不变。

