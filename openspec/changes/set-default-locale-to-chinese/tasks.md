# Tasks

## 1. Docusaurus 配置调整

- [x] 1.1 修改 `docusaurus.config.ts` 中的 `i18n` 配置，将 `defaultLocale` 变更为 `"zh-Hans"`，并将 `locales` 设置为 `["zh-Hans", "en"]`。

## 2. 文档目录结构迁移

- [x] 2.1 在项目根目录下创建临时文件夹 `temp_docs`。
- [x] 2.2 将当前 `docs/` 下的英文 Markdown/MDX 文档和子文件夹，完整移动到 `temp_docs/` 中。
- [x] 2.3 将现有的 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/` 下的中文翻译文档和子文件夹，完整移动到 `docs/` 目录下。
- [x] 2.4 在 `i18n/` 下递归创建 `en/docusaurus-plugin-content-docs/current/` 目录。
- [x] 2.5 将 `temp_docs/` 中暂存的英文文档和子文件夹，完整移动到 `i18n/en/docusaurus-plugin-content-docs/current/` 目录下。
- [x] 2.6 清理冗余目录，删除 `temp_docs/` 以及已空的原 `i18n/zh-Hans/docusaurus-plugin-content-docs` 目录。

## 3. 验证与测试

- [ ] 3.1 运行 `npm run build` 执行项目打包，验证是否存在损坏的本地图片或 markdown 相对链接。
- [ ] 3.2 启动本地开发服务，访问网站首页 `http://localhost:3000` 确认默认显示中文文档。
- [ ] 3.3 切换导航栏语言，验证访问 `/en/` 时英文文档展示正确，且无 404 错误。
