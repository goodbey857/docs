---
sidebar_position: 5
title: "Document Comparison"
---

# 📑 对比两个版本的文档 {#compare-two-versions-of-a-document}

上传合同或提案的两个版本，即可获得关于具体发生了哪些改动的清晰总结。

> **您：** $Document Comparator <br/>
> *（上传 contract_v1.docx 和 contract_v2.docx）* <br/>
> 对比这两个版本。重点关注付款条款和责任限制的变化。

## AI 执行的操作 {#what-the-ai-does}

1. 读取两个文档（Open Terminal 原生支持 .docx 格式）
2. 计算段落/句子级别的文本差异（Diff）
3. 将所有修改进行分类：仅格式调整、微调措辞、实质性更改
4. 突出显示您特别询问的特定领域（如付款条款、责任限制）
5. 创建一份对比报告，提供关键修改的并排（side-by-side）视图

{/* TODO: Screenshot — Chat showing the AI's analysis: "Found 14 changes. 3 substantive:" followed by a highlighted comparison showing a payment term change ("Net 30" → "Net 60") with surrounding context. */}

{/* TODO: Screenshot — A generated diff report showing additions in green and removals in red, with change categories labeled. */}

## 技能指令内容 {#skill-content}

将以下内容复制到 **Workspace → Skills → Create** 中：

```markdown
---
name: document-comparator
description: 对比两个文档版本并突出显示有实质意义的更改
---

## 文档对比

当被要求对比文档时：

1. **读取两个版本**并提取完整文本
2. **计算差异**：使用 Python 的 difflib 在段落或句子级别计算文本差异
3. **对每一项更改进行分类**：
   - 仅格式调整（空格、大小写）
   - 微调措辞（同义词替换、意思澄清）
   - 实质性更改（数值、日期、条款、责任义务、新加入/删除的条款）
4. **如果用户提到了感兴趣的特定领域**（例如，“付款条款”），在两个文档中搜索这些章节并呈送针对性的重点对比
5. **创建报告**，包括：
   - 按类别归纳的修改总结
   - 包含完整上下文的实质性修改明细
   - 关键章节的并列（side-by-side）对比图
6. **保存**为 Markdown 和 HTML 格式

务必将影响到财务条款、法律责任义务或截止日期的修改重点标记出来。
```
