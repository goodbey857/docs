---
sidebar_position: 40
title: "Firefox 侧边栏"
---

## 🦊 Firefox AI 聊天机器人侧边栏 {#firefox-ai-chatbot-sidebar}

# 在 Mozilla Firefox 中将 Open WebUI 集成为本地 AI 聊天机器人浏览器助手

:::warning

本教程由社区贡献，Open WebUI 团队不提供官方支持。它仅作为如何针对特定用例自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。

:::

## 前提条件 {#prerequisites}

在 Mozilla Firefox 中将 Open WebUI 集成为 AI 聊天机器人浏览器助手之前，请确保您已具备：

- Open WebUI 实例 URL（本地或域名）
- 已安装 Firefox 浏览器

## 在 Firefox 中启用 AI 聊天机器人 {#enabling-ai-chatbot-in-firefox}

1. 点击汉堡菜单按钮（右上角的三个水平线按钮，就在 `X` 关闭按钮下方）
2. 打开 Firefox 设置
3. 点击 `Firefox Labs` 部分
4. 开启 `AI Chatbot` 选项

或者，您也可以通过 `about:config` 页面启用 AI 聊天机器人（在下一节中说明）。

## 配置 about:config 设置 {#configuring-aboutconfig-settings}

1. 在 Firefox 地址栏中输入 `about:config`
2. 点击“接受风险并继续”
3. 搜索 `browser.ml.chat.enabled`，如果尚未通过 Firefox Labs 启用，请将其切换为 `true`
4. 搜索 `browser.ml.chat.hideLocalhost` 并将其切换为 `false`

### `browser.ml.chat.prompts.<index>` {#browsermlchatprompts}

要添加自定义提示词（prompts），请执行以下步骤：

1. 搜索 `browser.ml.chat.prompts.<index>`（将 `{#}` 替换为数字，例如 `0`、`1`、`2` 等）
2. 点击 `+` 按钮以添加新的提示词
3. 输入提示词的标签、值和 ID（例如：`{"id":"My Prompt", "value": "This is my custom prompt.", "label": "My Prompt"}`）
4. 根据需要重复此过程以添加更多提示词

### browser.ml.chat.provider {#browsermlchatprovider}

1. 搜索 `browser.ml.chat.provider`
2. 输入您的 Open WebUI 实例 URL，包括任何可选参数（例如：`https://my-open-webui-instance.com/?model=browser-productivity-assistant&temporary-chat=true&tools=jina_web_scrape`）

## Open WebUI 的 URL 参数 {#url-parameters-for-open-webui}

以下 URL 参数可用于自定义您的 Open WebUI 实例：

### 模型与模型选择 {#models-and-model-selection}

- `models`：为聊天会话指定多个模型（逗号分隔的列表）（例如：`/?models=model1,model2`）
- `model`：为聊天会话指定单个模型（例如：`/?model=model1`）

### YouTube 视频转录 {#youtube-transcription}

- `youtube`：提供 YouTube 视频 ID 以在聊天中转录该视频（例如：`/?youtube=VIDEO_ID`）

### 网页搜索 {#web-search}

- `web-search`：通过将此参数设置为 `true` 来启用网页搜索功能（例如：`/?web-search=true`）

### 工具选择 {#tool-selection}

- `tools` 或 `tool-ids`：指定要在聊天中激活的工具 ID 列表（逗号分隔）（例如：`/?tools=tool1,tool2` 或 `/?tool-ids=tool1,tool2`）

### 通话悬浮层 {#call-overlay}

- `call`：通过将此参数设置为 `true`，在聊天界面中启用视频或通话悬浮层（例如：`/?call=true`）

### 初始查询提示词 {#initial-query-prompt}

- `q`：设置聊天的初始查询或提示词（例如：`/?q=Hello%20there`）

### 临时会话 {#temporary-chat-sessions}

- `temporary-chat`：通过将此参数设置为 `true`，将聊天标记为临时会话（例如：`/?temporary-chat=true`）
  - *注意：在临时会话中，文档处理仅在前端进行。需要后端解析的复杂文件可能无法工作。*

有关 URL 参数及其使用方法的更多信息，请参阅 https://docs.openwebui.com/features/chat-conversations/chat-features/url-params。

## 其他 about:config 设置 {#additional-aboutconfig-settings}

可以调整以下 `about:config` 设置进行进一步的自定义：

- `browser.ml.chat.shortcuts`：启用 AI 聊天机器人侧边栏的自定义快捷键
- `browser.ml.chat.shortcuts.custom`：为 AI 聊天机器人侧边栏启用自定义快捷键
- `browser.ml.chat.shortcuts.longPress`：设置快捷键的长按延迟时间
- `browser.ml.chat.sidebar`：启用 AI 聊天机器人侧边栏
- `browser.ml.checkForMemory`：在加载模型前检查可用内存
- `browser.ml.defaultModelMemoryUsage`：设置模型的默认内存使用量
- `browser.ml.enable`：在 Firefox 中启用机器学习（machine learning）功能
- `browser.ml.logLevel`：设置机器学习功能的日志级别
- `browser.ml.maximumMemoryPressure`：设置最大内存压力阈值
- `browser.ml.minimumPhysicalMemory`：设置所需的最小物理内存
- `browser.ml.modelCacheMaxSize`：设置模型缓存的最大容量
- `browser.ml.modelCacheTimeout`：设置模型缓存的超时时间
- `browser.ml.modelHubRootUrl`：设置模型枢纽（model hub）的根 URL
- `browser.ml.modelHubUrlTemplate`：设置模型枢纽的 URL 模板
- `browser.ml.queueWaitInterval`：设置队列等待间隔
- `browser.ml.queueWaitTimeout`：设置队列等待超时时间

## 访问 AI 聊天机器人侧边栏 {#accessing-the-ai-chatbot-sidebar}

要访问 AI 聊天机器人侧边栏，请使用以下方法之一：

- 按 `CTRL+B` 打开书签侧边栏，然后切换到 AI Chatbot
- 按 `CTRL+Alt+X` 直接打开 AI 聊天机器人侧边栏
