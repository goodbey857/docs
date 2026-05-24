---
sidebar_position: 3
title: "Research Assistant"
---

# 🔍 针对任何主题进行研究和总结 {#research-and-summarize-any-topic}

向 AI 提出您想调研的问题，它便会从网络中搜集相关信息，整理归纳，并最终撰写一份结构化且思路清晰的调研简报。

> **您：** $Research Assistant <br/>
> 固态电池目前的发展状况如何？有哪些关键厂商？商业化时间表是什么？

## AI 执行的操作 {#what-the-ai-does}

1. 使用 `curl` 从相关的技术新闻网站、公司官网及专业评测文章中获取最新内容
2. 解析 HTML 剥离干扰项，只提取有价值的核心文本
3. 交叉比对来自于多个独立信息源的事实和数据
4. 产出一份排版优美、结构分明的 Markdown 简报，包含小节标题、信息源引用以及对比表格
5. 同时保存为 Markdown 文件和 PDF 报告

{/* TODO: Screenshot — Chat showing the AI gathering information from 6+ sources and producing a structured briefing document. The file browser shows research_briefing.md being previewed with headers, bullet points, and a comparison table. */}

{/* TODO: Screenshot — The briefing document showing an executive summary, a comparison table of key companies and their technology approaches, and a source list with URLs. */}

## 技能指令内容 {#skill-content}

将以下内容复制到 **Workspace → Skills → Create** 中：

```markdown
---
name: research-assistant
description: 从网络中搜集特定主题信息并生成结构化调研简报
---

## 调研助手

当被要求针对某一主题进行调研时：

1. **先制定调研计划**：梳理并确定 3-5 个最具研究价值的角度和切入点
2. **搜集信息**：使用 curl 从权威信息源获取内容。利用 beautifulsoup4 解析 HTML 提取核心文本
3. **针对每个信息来源，记录以下内容**：
   - 核心论点及关键数据支持
   - 发布日期/更新时间
   - 该信息源的权威性/可信度评估
4. **组织成文档结构**：
   - 执行摘要（限 3 句话）
   - 按主题逻辑排列的研究发现
   - 适当加入对比表格以方便横向对比
   - 标明 URL 的完整信息来源列表
5. **标记冲突内容**：若不同来源存在分歧或数据打架，予以客观标注说明
6. **保存**为 Markdown 格式以及可选的 PDF 格式

请务必将来自第三方信息源的事实与您自身的分析推理清晰区隔开来。
```
