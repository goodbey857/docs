---
sidebar_position: 1
title: "Code Execution"
---

# 代码执行 {#code-execution}

Open Terminal 允许 AI 实时编写、执行和调试代码。它涵盖了完整的开发周期 —— 编写脚本、运行它、读取错误信息，并不断进行迭代直到结果正确。

---

## 数据可视化 {#data-visualization}

> **您：** 创建一个展示人口最多的前 10 个国家的图表。

AI 会编写一个 Python 脚本并执行它，随后保存输出。结果将自动显示在文件浏览器中。

![AI creating and running a Python script with output](/images/open-terminal-ai-code-execution.png)

---

## 下载与处理文件 {#downloading-and-processing-files}

> **您：** 下载该网页中的图片并按大小排序。

AI 会安装所需的软件包、编写脚本、下载文件并组织它们：

![AI installing a library and running a script](/images/open-terminal-ai-install-run.png)

:::tip 依赖项自动安装
在 Docker 模式下，AI 可以根据需要安装软件包。如果任务需要尚未预装的库，AI 会在继续执行任务前自动进行安装。
:::

---

## 错误自我修正 {#self-correcting-errors}

当代码执行失败时，AI 会读取错误输出并进行调整：

> **您：** 抓取该新闻网站上的所有文章标题。

AI 编写了抓取脚本，但遇到了意料之外的页面布局，接着读取了 `AttributeError` 堆栈追踪信息，调整了 CSS 选择器，并重新运行且最终成功。

![AI detecting an error, fixing the script, and running it successfully](/images/open-terminal-ai-debug-fix.png)

---

## 多步骤项目脚手架 {#multi-step-project-scaffolding}

> **您：** 创建一个带有网页界面和数据库的待办事项（To-Do List）应用。

AI 将：
1. 创建项目文件（HTML、CSS、JavaScript、Python 后端）
2. 安装依赖项
3. 设置数据库
4. 启动服务器
5. 在网页预览（web preview）中验证结果

![AI listing files and describing the project structure](/images/open-terminal-ai-file-listing.png)

---

## 系统查询 {#system-queries}

> **您：** 检查是什么占用了最多的磁盘空间。

![AI analyzing disk usage and identifying large files](/images/open-terminal-ai-disk-usage.png)

---

## 可用语言 {#available-languages}

| 语言 | 状态 |
| :--- | :--- |
| Python | 已预装 |
| JavaScript (Node.js) | 已预装 |
| Bash | 始终可用 |
| Ruby | 已预装 |
| C / C++ | 编译器已预装 |

您也可以实时安装其他语言环境（如 Rust、Go、Java 等）。

## 相关内容 {#related}

- **[软件开发 →](./software-development)** — 仓库、测试、调试、重构、Git
- **[文档与数据分析 →](./file-analysis)** — 电子表格、PDF、Word 文档
- **[Web 开发 →](./web-development)** — 构建和预览网站
- **[系统自动化 →](./system-automation)** — 文件管理、备份、批量操作
