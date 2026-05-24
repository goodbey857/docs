---
sidebar_position: 2
title: "Analyze Documents & Data"
---

# 分析您的文档和数据 {#analyze-your-documents-and-data}

有一大堆电子表格、PDF、Word 文档或电子邮件需要梳理分析？直接把它们拖拽到文件浏览器中，让 AI 帮您阅读。Open Terminal 可以打开并理解所有这些常见格式 —— 无需任何特殊设置。

## 它能读取哪些文件类型？ {#what-file-types-can-it-read}

| 类别 | 格式 |
| :--- | :--- |
| **电子表格** | Excel (.xlsx, .xls)、OpenDocument (.ods)、CSV |
| **文档** | Word (.docx)、OpenDocument (.odt)、富文本 (.rtf)、PDF |
| **演示文稿** | PowerPoint (.pptx)、OpenDocument (.odp) |
| **其他** | 电子邮件 (.eml)、电子书 (.epub)、纯文本、HTML、Markdown、JSON、XML |

AI 可以直接在本地读取所有这些格式，**无需将它们上传到任何外部服务**。您的文件内容完全保留在您自己的服务器上并在本地进行处理。

---

## “帮我总结这份报告” {#summarize-this-report}

> **您：** *（直接拖放一份 PDF 文件到文件浏览器中）* <br/>
> 你能帮我阅读这份季度报告并给出关键要点吗？

AI 会打开该 PDF，仔细阅读，并为您提供一份简洁的总结 —— 提取出收入数据、关键决策、显著的变化以及任何重要的内容。

![AI reading and analyzing file contents](/images/open-terminal-ai-csv-analysis.png)

---

## “帮我梳理所有的发票” {#go-through-all-those-invoices}

> **您：** /invoices 文件夹下大约有 30 张发票。你能帮我全部阅读一下，并制作一份包含供应商名称、日期和金额的电子表格吗？

AI 将打开该文件夹中的每一个文件（即使它们是 PDF 和 Word 文档混合在一起的），提取出其中的数据，并为您创建一份可供下载的整洁的电子表格。

![AI listing files and providing structured analysis](/images/open-terminal-ai-file-listing.png)

---

## “这些邮件里提到了哪些截止日期？” {#what-do-these-emails-say-about-the-deadline}

> **您：** *（上传了几封 .eml 文件）* <br/>
> 帮我通读这些邮件，找出所有提到截止日期或到期日的地方。

AI 会读取这些电子邮件文件（包括发件人、日期、主题和正文），并为您汇总出所有相关信息。

![AI reading files and extracting specific information](/images/open-terminal-ai-file-listing.png)

---

## “帮我分析这些数据并画一张图表” {#analyze-this-data-and-make-a-chart}

> **您：** *（将 sales_data.xlsx 拖放到文件浏览器中）* <br/>
> 帮我按地区细分销售额，并画一张饼图。

AI 将读取该电子表格，处理其中的数据，绘制出图表，并将其保存为图片以供您随时预览和下载。

![AI analyzing sales data and summarizing by product](/images/open-terminal-ai-csv-analysis.png)

---

## “检索所有这些文档” {#search-across-all-these-documents}

> **您：** 帮我检索 /contracts 文件夹下的所有内容，查找包含 “termination clause”（终止条款）或 “cancellation”（取消）的地方。

AI 将检索该文件夹下的每一个文件 —— 无论是 PDF、Word 文档、电子表格还是其他格式 —— 并准确告诉您它在什么位置找到了匹配项。

![AI searching across files for specific content](/images/open-terminal-ai-file-listing.png)

:::tip 无需建索引
与传统的搜索引擎或 RAG 系统不同，AI 在您每次提出请求时都会实时阅读文件。这意味着它能看到磁盘上的最新版本 —— 无需重新索引，没有同步延迟，也不需要维护和管理数据库。
:::

---

## 处理大文件 {#working-with-large-files}

如果文档非常长，AI 会非常聪明地分段阅读，而不是一次性全部读完。您也可以要求它只关注特定部分：

> “仅读取本报告的执行摘要部分”

> “展示本电子表格的第 500 到 600 行”

## 更多尝试 {#more-things-to-try}

- **[从聊天中运行代码 →](./code-execution)** — AI 实时编写、运行和调试代码
- **[构建与预览网站 →](./web-development)** — 快速构建并实时迭代网页
- **[探索文件浏览器 →](../file-browser)** — 体验上传、预览、下载和编辑文件
