---
sidebar_position: 3
title: "Open Terminal"
---

# ⚡ Open Terminal

**为您的 AI 提供一台可以实际操作的电脑。**

Open Terminal 将实际的计算环境连接到 Open WebUI。AI 可以编写代码、执行代码、读取输出、修复错误并进行迭代，所有这一切都无需离开聊天界面。它可以处理文件、安装软件包、运行服务器并将结果直接返回给您。您可以在 Docker 容器中运行它以实现隔离，也可以直接在裸机（bare metal）上运行它以直接访问您的机器。

这正是创意转化为可用软件的场所。提出问题，获取运行脚本；描述一个网站，查看实时渲染；指向一个数据集，获取完成的报告。

![Open WebUI with Open Terminal, file browser sidebar and chat](/images/open-terminal-file-browser.png)

---

## 能力 {#capabilities}

### 数据分析与报告 {#data-analysis-and-reporting}

上传电子表格、CSV 或数据库。AI 会读取数据、运行分析脚本并生成图表或报告。

![AI analyzing data from a spreadsheet](/images/open-terminal-ai-csv-analysis.png)

### 文档搜索与提取 {#document-search-and-extraction}

将 AI 指向一个包含 PDF、Word 文档或电子邮件的文件夹。它会读取所有文件并返回结构化的结果：摘要、提取的字段或交叉引用。

{/* TODO: Screenshot — A chat where the user asks about the Johnson contract. The AI lists the files it found in a folder (contract_v2.docx, notes.pdf, invoice.xlsx) and provides a consolidated summary of relevant information from each. */}

### 包含实时预览的 Web 开发 {#web-development-with-live-preview}

AI 可以构建 HTML/CSS/JS 项目，启动预览服务器，并在 Open WebUI 内部渲染结果。通过在聊天中描述更改来不断进行迭代。

{/* TODO: Screenshot — A chat on the left side of the screen. On the right, a live website preview panel shows a clean event landing page with a banner, date, and registration button. */}

### 软件开发 {#software-development}

通过自然语言克隆仓库、运行测试套件、调试故障、重构代码以及使用 Git 进行协作。

### 文件与系统自动化 {#file-and-system-automation}

批量重命名、排序、去重、转换、压缩和组织文件。管理磁盘空间、安排备份、处理日志。

{/* TODO: Screenshot — A chat where the user asks "rename all the photos to include the date". The AI responds confirming "Renamed 43 files" with a before/after example: IMG_4521.jpg → 2025-03-15_IMG_4521.jpg. */}

---

## 关键特性 {#key-features}

| | |
| :--- | :--- |
| 🖥️ **代码执行** | 运行实际命令并返回输出 |
| 📁 **文件浏览器** | 在侧边栏浏览、上传、下载和编辑文件 |
| 📄 **文档读取** | PDF、Word、Excel、PowerPoint、RTF、EPUB、电子邮件 |
| 🌐 **网站预览** | 在 Open WebUI 内部实时预览 Web 项目 |
| 🔒 **隔离可选** | 在 Docker 容器中运行以进行沙箱隔离，或在裸机上运行以获取完整访问权限 |

---

## 开始使用 {#get-started}

**[安装指南 →](./setup/installation)** · **[连接到 Open WebUI →](./setup/connecting)**

:::info 理论上模型的要求
Open Terminal 需要支持 **原生函数调用（native function calling）** 的模型。前沿模型（GPT-5.4、Claude Sonnet 4.6、Gemini 3.1 Pro）可以很好地处理复杂的多步骤任务。较小的模型在执行简单命令时可能有效，但在更长的工作流程中可能会遇到困难。请在您的模型上 [启用原生函数调用](./setup/connecting#8-enable-native-function-calling)。
:::

---

## 使用场景 {#use-cases}

- **[代码执行](./use-cases/code-execution)** — 编写、运行和调试脚本
- **[软件开发](./use-cases/software-development)** — 仓库、测试、调试、重构、Git
- **[文档与数据分析](./use-cases/file-analysis)** — 电子表格、PDF、Word 文档、电子邮件
- **[Web 开发](./use-cases/web-development)** — 构建和预览网站
- **[系统自动化](./use-cases/system-automation)** — 文件管理、备份、批量操作
- **[高级工作流](./use-cases/advanced-workflows)** — 用于数据报告、研究、代码审查等的技能
- **[文件浏览器](./file-browser)** — 上传、预览和编辑文件

---

## 企业级多用户 {#enterprise-multi-user}

需要为您的团队提供独立的、基于用户的终端容器？**[Terminals](./terminals/)** 为每个用户配置一个专属的 Open Terminal 实例，并提供自动生命周期管理、资源控制和基于策略的环境。
