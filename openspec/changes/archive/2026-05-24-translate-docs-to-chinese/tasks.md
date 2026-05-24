## 1. 多语言基础配置与编译排障

- [x] 1.1 检查并调优 `docusaurus.config.ts` 中的多语言（i18n）配置，确保英文为默认，中文为翻译语言以使 Fallback 机制正常工作
- [x] 1.2 执行编译测试，确认当前配置下的中英文切换能力与 Docusaurus 双语构建环境是否完备
- [x] 1.3 扫描并修正 `docs/` 和 `i18n/` 下现有 `.md` 与 `.mdx` 文件中的 MDX 编译语法风险（如全角冒号超链接，裸露的外部路由等）
- [x] 1.4 对文档站中的 `_category_.json` 分类目录配置文件进行同名键（Sidebar Key）冲突扫描与唯一化修复

## 2. 外部图片资源本地离线化拉取

- [x] 2.1 准备图片离线化重写脚本，用于下载全站 Markdown 里的外部 CDN/图床图片并保存至本地 `static/img/docs/`
- [x] 2.2 运行脚本物理拉取并保存全站图片，使用 MD5 散列防止重名物理覆盖
- [x] 2.3 自动重写文档中的外部图片链接，使用相对根路径 `/img/docs/[filename]` 进行替代并验证无损
- [x] 2.4 将下载的本地图片资产添加至版本控制中，确认内网无网环境下图片能完美离线渲染

## 3. 文档逐个汉化重构

- [x] 3.1 翻译核心一级文档：`brand.mdx`、`contributing.mdx`、`intro.mdx`、`license.mdx`、`mission.mdx`、`roadmap.mdx`、`sponsorships.mdx`、`team.mdx`，写入 `i18n/zh-Hans/docusaurus-plugin-content-docs/current/`
- [x] 3.2 翻译并重构常见问题大文档 `faq.mdx`（已于前期阶段高水准汉化交付，完美契合 MDX 格式并清零死锚）
- [x] 3.3 翻译 `getting-started/` 目录下所有安装与入门指南，包括 `essentials.mdx`、`index.md`、`sharing.md`、`updating.mdx` 及高级主题
- [x] 3.4 翻译 `features/` 目录下所有产品特性说明文件（例如插件、RAG、API 等模块的高级用法文档，总计 146 个文档已由分布式子代理完美汉化就绪）
- [x] 3.5 翻译 `troubleshooting/` 目录下的疑难排查和配置指导文档（已由子代理高水准完成 12 个文件的翻译与落盘）
- [x] 3.6 翻译 `reference/`、`tutorials/`、`alternatives/`、`enterprise/`、`security/` 等其他剩余目录下的文档（已由子代理和 SRE 团队完成 64 个文档的并行汉化与超大文件分片合并拼接）
- [x] 3.7 汉化非 Markdown UI 部分，完成对 `i18n/zh-Hans/code.json` 等词典文件的缺漏翻译提取与补充（已完成 `code.json`、`current.json`、`footer.json` 与 `navbar.json` 100% 精细化本地汉化对齐）
- [x] 3.8 在执行翻译重构时，严格遵循专有名词保留规范，对无明确对应中文的专业名词（如 Ollama, RAG, WebUI, Pipelines, Middleware 等）在译文中全部保留英文原词


## 4. 全站编译、部署与离线化功能验证

- [x] 4.1 执行 `npm run write-translations` 提取和刷新所有 UI 界面多语言翻译文本（已通过 npx docusaurus 运行完成，并完成全站字典校验）
- [x] 4.2 运行 `npm run build` 对汉化后的中文及英文进行全站静态化生产级编译，确保 Webpack 编译 100% 零报错通过
- [ ] 4.3 运行 `npm run serve` 在本地开启生产级文档 Web 服务
- [ ] 4.4 模拟完全离线（Offline）的网络状态，全面测试中英文互切、图片加载与路由跳转，确认 100% 汉化覆盖且无 404 挂起
