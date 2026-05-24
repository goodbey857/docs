# translate-docs-to-chinese Specification

## Purpose
TBD - created by archiving change translate-docs-to-chinese. Update Purpose after archive.
## Requirements
### Requirement: Complete Chinese Translation
系统 MUST 提供 `docs` 目录下所有源文档的简体中文翻译。所有的中文翻译文件必须完整对应存放于 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 的相应子路径中，且原文档的 MDX 标签、代码块、超链接和复杂逻辑结构在翻译过程中必须被 100% 完好保留。同时在翻译时，对于无明确对应中文的专业名词（如 RAG, Ollama, Pipelines 等），系统必须保留其英文表达以保证技术表意准确。

#### Scenario: Verify translation completeness
- **WHEN** 对比检查 `docs/` 和 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 中的目录结构与文件，并抽样检查技术名词翻译
- **THEN** 每一个英文源文件均在中文翻译路径下具有同名的 `.md` 或 `.mdx` 译文文件，内容无阶段性截断，代码块和渲染组件（如 `<Tabs>`、`<SponsorList>` 等）格式完美无损，且无中文对应词的技术专业名词被规范地保留为英文表达。

### Requirement: Smooth Bilingual Locale Switching
系统 MUST 在 Docusaurus 中支持中英文双语平滑切换。当用户在导航栏切换语言为“简体中文”时，系统必须正确渲染中文版本的文档页面。如果部分新增或尚未汉化的文档缺失中文翻译，系统必须自动触发 Fallback 机制显示英文源文档，严禁在切换语言时产生任何 404 或 Page Not Found 错误。

#### Scenario: Locale switcher testing
- **WHEN** 用户在顶部导航栏切换语言为“简体中文”或“English”
- **THEN** 页面立刻更新为对应的语言版本，URL 路由自适应改变，所有文档内容能无缝流畅渲染，完全不产生 404 错误。

### Requirement: Intranet Offline Localized Assets
文档系统中引用的所有外部图床/CDN图片（如 GitHub、Cloudflare 等）在汉化重构中 MUST 被全部下载并存储至本地静态资源路径 `static/img/docs/` 下。文档中的图片超链接必须被同步自动重写为自适应相对根路径 `/img/docs/[filename]`，以确保在完全断网的纯内网离线环境中所有文档图片和架构图均能流畅加载。

#### Scenario: Offline image loading validation
- **WHEN** 浏览器在完全断网（Offline）的仿真环境下访问已翻译的中文文档
- **THEN** 所有插图均以高清品质正常物理显示，不显示破图或请求挂起，且 HTML 源码中所有的 `src` 均指向 `/img/docs/` 下的本地安全散列化图片。

### Requirement: Sidebar Category Compilation Without Conflict
在不同文档目录下如果存在同名的分类目录（例如 `_category_.json` 中的 label 属性相同），系统 MUST 能够为每个目录自动生成或分配唯一的 `"key"` 属性，从而彻底规避 Docusaurus 提取多语言键时产生的冲突，保障项目的静态生产编译能够 100% 成功通过。

#### Scenario: Production build compatibility
- **WHEN** 运行 `npm run build` 进行全站的静态化生产级编译
- **THEN** Webpack 编译顺利完成，无任何 "Multiple docs sidebar items produce the same translation key" 的致命冲突报错。

