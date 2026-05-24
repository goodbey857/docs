---
sidebar_position: 4
title: "Automate Tasks"
---

# 自动化任务 {#automate-tasks}

Open Terminal 不仅仅是用于运行代码。AI 还可以通过对话管理文件、整理文件夹、批量处理数据、执行备份以及自动化各种重复性工作。

---

## “重命名并整理这些文件” {#rename-and-organize-these-files}

> **您：** 我 /photos 文件夹下有 200 张照片，文件名类似于 IMG_4521.jpg。请重命名它们以包含日期，并按月份分类到相应的文件夹中。

AI 会读取文件日期、重命名所有照片并创建按月划分的文件夹：

![AI creating and renaming files with date prefixes](/images/open-terminal-ai-file-rename.png)

---

## “查找并删除重复文件” {#find-and-remove-duplicates}

> **您：** 我的 documents（文档）文件夹下有任何重复的文件吗？

AI 将检查文件大小和内容以找到完全相同的重复文件，随后询问您该如何处理：

![AI analyzing files with disk usage details](/images/open-terminal-ai-disk-usage.png)

---

## “备份该文件夹” {#back-up-this-folder}

> **您：** 创建 /projects 文件夹的 zip 备份，并在文件名中包含今天的日期。

![AI executing system automation commands](/images/open-terminal-ai-file-rename.png)

---

## “转换这些文件” {#convert-these-files}

> **您：** 将该文件夹下的所有 .png 截图转换为 .jpg，并将它们的尺寸缩小一半。

AI 会使用图像处理工具（在 Docker 镜像中预装）进行批量转换和调整尺寸：

![AI using run_command for batch file operations](/images/open-terminal-ai-install-run.png)

---

## “检查系统状态” {#check-on-the-system}

> **您：** 还剩多少磁盘空间？有什么需要清理的大文件吗？

![AI checking disk usage and analyzing storage](/images/open-terminal-ai-disk-usage.png)

---

## “对文件夹里的每一个文件执行操作” {#do-this-to-every-file-in-the-folder}

> **您：** 对于 /data 文件夹下的每一个 CSV 文件，添加一行包含 “Name, Date, Amount”（姓名、日期、金额）的表头行并保存。

AI 将编写一个脚本，依次处理每一个文件，并向您汇报处理结果：

![AI reading and analyzing CSV data](/images/open-terminal-ai-csv-analysis.png)

---

## 预装工具 {#pre-installed-tools}

Docker 镜像中预装了常用的自动化工具：

| 您想做的事 | 可用工具 |
| :--- | :--- |
| 从互联网下载文件 | curl, wget |
| 处理 JSON 数据 | jq |
| 压缩/解压文件 | zip, tar, gzip, 7z |
| 处理图片与视频 | ffmpeg, ImageMagick（如果已安装） |
| 处理数据库 | sqlite3 |
| 在服务器之间传输文件 | rsync, scp |

如果某个工具尚未安装，AI 可以实时执行安装（例如 `sudo apt install ...`）。

## 更多尝试 {#more-things-to-try}

- **[从聊天中运行代码 →](./code-execution)** — AI 实时编写、运行和调试代码
- **[分析文档与数据 →](./file-analysis)** — 电子表格、PDF、Word 文档、电子邮件
- **[构建与预览网站 →](./web-development)** — 快速构建并实时迭代网页
