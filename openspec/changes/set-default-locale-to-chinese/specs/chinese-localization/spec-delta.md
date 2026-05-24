# chinese-localization Specification

## MODIFIED Requirements

### Requirement: i18n 多语言框架配置
系统 MUST 通过 Docusaurus 配置支持简体中文（zh-Hans）和英文（en）双语展示，且将 `zh-Hans` 作为默认的 `defaultLocale` 语言。同时，在页面右上角的导航栏中，必须存在一个能够顺畅切换中英文的 Locale 选择下拉菜单。

#### Scenario: 默认展示中文页面且支持切换
- **WHEN** 用户首次访问在线文档网站的根地址
- **THEN** 系统 SHALL 默认渲染简体中文版页面，并在右上角导航栏中显示 Locale 选择下拉菜单，允许用户一键切换至 English 语言。
