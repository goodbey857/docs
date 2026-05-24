## 1. 国际化框架搭建与配置

- [x] 1.1 修改 `docusaurus.config.ts`，将 `i18n` 块更新为以 `zh-Hans` 为默认语言，`en` 为备选语言，并配置 Locale 的标签。
- [x] 1.2 修改 `docusaurus.config.ts` 中的 `themeConfig.navbar.items`，添加 Locale 下拉切换菜单。
- [x] 1.3 运行 `npm run write-translations -- --locale zh-Hans` 命令，初始化中文翻译资源文件夹。

## 2. 通用 UI 文本翻译

- [x] 2.1 翻译 `i18n/zh-Hans/code.json`，完成 Docusaurus 默认插件及主页 React 交互文本的汉化。
- [x] 2.2 翻译 `i18n/zh-Hans/docusaurus-theme-classic/navbar.json`，汉化顶部导航栏的标签页名字。
- [x] 2.3 翻译 `i18n/zh-Hans/docusaurus-theme-classic/footer.json`（若生成），汉化底部页脚标题和链接名称。

## 3. 核心文档地道翻译 (Docs Translation)

- [x] 3.1 创建中文文档目标目录 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 及其子目录结构。
- [x] 3.2 翻译主导言文档：将 `docs/intro.mdx` 翻译并写入 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/intro.mdx`。
- [x] 3.3 翻译快速入门模块：翻译 `docs/getting-started/` 下的核心文档（如安装指南、配置指南等），写入中文对应路径。
- [x] 3.4 翻译常见问题解答：将 `docs/faq.mdx` 进行高水准汉化，写入中文对应路径，注意处理好内部的锚点引用。

## 4. 构建验证与发布准备

- [x] 4.1 运行本地开发服务 `npm run start -- --locale zh-Hans`，手动在浏览器中巡检中文界面，校验语言切换下拉菜单的正常性。
- [x] 4.2 运行生产包构建命令 `npm run build`，严格检查是否存在断链（Broken Links）、锚点跳转失效或 React 编译错误。
