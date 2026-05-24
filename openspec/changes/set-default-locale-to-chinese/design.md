## Context

当前 Open WebUI 中文文档项目使用 Docusaurus 框架。其默认语言（defaultLocale）在 `docusaurus.config.ts` 中被设置为 `en`，而简体中文（`zh-Hans`）则作为第二语言（locale）配置。
因此，两套文档文件的存放路径如下：
- **英文文档（默认语言）**：存放在项目根目录下的 `docs/` 目录中。
- **中文文档（备选语言）**：存放在项目目录 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 下。

为了将系统的默认语言修改为简体中文（即国内用户直接访问根域名 `/` 就能看到中文），必须将系统的默认语言修改为 `zh-Hans`。在 Docusaurus 的运行机制下，默认语言的文档必须置于主 `docs/` 目录下，而非默认语言的文档（此处将变为英文 `en`）则需要迁移到 `i18n/en/docusaurus-plugin-content-docs/current/` 目录下。因此需要进行配置修改以及对应的文档目录大互换。

## Goals / Non-Goals

**Goals:**
- 修改 `docusaurus.config.ts`，将 `i18n.defaultLocale` 变更为 `"zh-Hans"`，并将 `locales` 设置为 `["zh-Hans", "en"]`。
- 将 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 目录下的所有中文文档和目录结构，完整迁移到根目录的 `docs/` 下。
- 将目前主目录 `docs/` 下的英文文档和目录结构，完整迁移到新建的 `i18n/en/docusaurus-plugin-content-docs/current/` 目录下。
- 确保 Docusaurus 编译构建（Build）能正常通过，且本地多语言路由和导航栏切换按钮能顺畅跳转。

**Non-Goals:**
- 对现有中文翻译文档或英文文档的内容进行大范围的修改与润色。
- 修改现有的部署脚本或 CI/CD 配置（默认 Docusaurus 编译命令 `npm run build` 不变）。

## Decisions

### 决策一：通过“过渡目录”实现 `docs/` 和 `i18n/zh-Hans/` 的目录安全物理互换
为了防止直接移动导致的文件覆盖或丢失，我们将通过本地脚本/命令行，使用一个过渡目录 `temp_docs` 进行如下操作：
1. 新建本地临时过渡目录 `temp_docs/`。
2. 将当前 `docs/`（英文原版）的所有文件和目录移动至 `temp_docs/`。
3. 将当前 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/`（中文翻译版）的所有文件和目录移动至 `docs/`。
4. 在 `i18n/` 下新建 `en/docusaurus-plugin-content-docs/current/` 目录。
5. 将 `temp_docs/`（英文文档）的所有文件和目录移动至 `i18n/en/docusaurus-plugin-content-docs/current/`。
6. 清理空目录，移除 `temp_docs/` 以及原中文文档多余的 `i18n/zh-Hans/docusaurus-plugin-content-docs` 目录结构。

### 决策二：调整 `docusaurus.config.ts` 中的 `i18n` 设置
需要对 `i18n` 配置进行如下调整：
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
	},
```
这样做能使得 Docusaurus 默认加载 `docs/` 下的中文文档，而在 `/en/` 路由下加载 `i18n/en` 下的英文文档。

## Risks / Trade-offs

- **[Risk 1]：文档内静态图片或资源的相对路径失效**
  - **分析**：在 Docusaurus 中，`i18n/en/.../current/` 的深度和原先的 `i18n/zh-Hans/.../current/` 是一致的。但因为其层级为三层（i18n -> en -> docusaurus-plugin-content-docs -> current），而主目录 `docs/` 深度是一层，原来文档中如果有使用相对路径引用 `static/` 目录资源的链接（例如 `../../static/...`），在目录迁移后（英文文档挪到三层深度的 `i18n/en`，中文文档挪到一层深度的 `docs`），可能会产生引用失效。
  - **缓解措施**：
    - Docusaurus 推荐在 Markdown 中以 `@site/static/...` 或从根目录相对引用的方式加载图片。
    - 互换后，使用 `npm run build` 执行打包测试，通过 Broken Links 检测系统，发现并修复所有路径错误的引用。

- **[Risk 2]：其他 i18n 翻译资源（如 `code.json` 和 `docusaurus-theme-classic`）需要适配**
  - **分析**：原来 `zh-Hans` 作为备选语言时，其 UI 翻译在 `i18n/zh-Hans/code.json` 和 `i18n/zh-Hans/docusaurus-theme-classic/` 中。现在 `zh-Hans` 成为默认语言，UI 的默认值（直接在 `docusaurus.config.ts` 中写的 Label）应该默认设为中文，而英文版则需要在 `i18n/en` 中提供对应的 `code.json` 以翻译为英文。
  - **缓解措施**：
    - 我们需要检查 `i18n/zh-Hans/code.json` 的内容，并将英文对应的 UI 翻译提取到 `i18n/en/` 下。如果不需要深度翻译（很多英文原本就是配置中的默认文本），我们需要确保 Docusaurus 在找不到对应 translation 时能正常 fallback。
