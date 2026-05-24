---
sidebar_position: 8
title: "Competitive Analysis"
---

# 🌐 竞争对手分析 {#competitive-analysis}

抓取竞争对手的定价页面并构建对比分析。

> **您：** $Competitive Analyst <br/>
> 检查这 5 家竞争对手的网站，并将他们的定价方案与我们的进行对比。

## AI 执行的操作 {#what-the-ai-does}

1. 获取每个竞争对手的定价页面
2. 解析 HTML 以提取方案名称、价格和功能列表
3. 规范化定价（如月付 vs 年付）
4. 构建一个对比电子表格，并突出显示关键差异
5. 撰写战略性观察建议

{/* TODO: Screenshot — File browser previewing competitor_pricing.csv as a table: rows for features, columns for competitors, with prices and ✓/✗ marks. */}

{/* TODO: Screenshot — The summary: "Key findings: Competitor A has a free tier, Competitor C is 30% cheaper on Pro, but we're the only one with 24/7 support included." */}

## 技能指令内容 {#skill-content}

将以下内容复制到 **Workspace → Skills → Create** 中：

```markdown
---
name: competitive-analyst
description: 抓取竞争对手网站并构建定价/功能对比表
---

## 竞争对手分析

在分析竞争对手时：

1. **使用 curl** 获取页面内容。设置 user-agent 标头并处理重定向
2. **使用 beautifulsoup4 解析 HTML** 以提取：
   - 方案名称和价格
   - 功能列表
   - 促销优惠（免费试用、折扣）
3. **规范化数据**：在需要时将年费转换为月均价格
4. **创建一个对比 CSV 电子表格**，其中竞争对手作为列，各项功能作为行
5. **撰写战略性观察**：我们在哪里更便宜/更贵？竞争对手有哪些我们没有的功能？
6. **标注日期**（因为价格经常变动）

请将发现呈现为具有可操作性的洞察，而不仅仅是原始数据。
```
