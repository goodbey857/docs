---
sidebar_position: 6
title: "Finance Dashboard"
---

# 💰 个人财务分析仪表盘 {#personal-finance-dashboard}

上传银行流水对账单，获取详尽的消费支出分析以及对应的可视化图表。

> **您：** $Finance Analyzer <br/>
> *（直接将 3 份 CSV 格式的银行账单拖放到文件浏览器中）* <br/>
> 分析我过去 3 个月内的支出情况。我的钱花到哪里去了？

## AI 执行的操作 {#what-the-ai-does}

1. 读取所有的 CSV 账单文件，并将不同的格式进行标准化对齐
2. 智能分类每笔交易：日用百货、外出就餐、服务订阅、交通出行等
3. 识别周期性的重复收费扣款，并重点标注出任何不寻常的扣款
4. 创建一个直观的仪表盘，展示月度消费趋势、品类细分以及最大消费商家
5. 提示异常情况：比如异常的高额扣款、新增的月度订阅以及疑似重复的刷卡

{/* TODO: Screenshot — File browser previewing a generated spending_dashboard.html: pie chart of spending categories, bar chart of monthly trends, table of top merchants. */}

{/* TODO: Screenshot — The anomaly report: "3 things to check: $450 charge to 'TECHSTORE' on Feb 15 (unusually large), new $14.99/month subscription to 'StreamPlus', possible duplicate $89.00 charge on March 3 and 5." */}

## 技能指令内容 {#skill-content}

将以下内容复制到 **Workspace → Skills → Create** 中：

```markdown
---
name: finance-analyzer
description: 分析银行流水对账单并创建包含图表的消费报告
---

## 财务数据分析

当被要求分析银行流水对账单时：

1. **读取所有文件**并将核心数据列标准化（交易日期、交易描述、交易金额、交易类型）。优雅处理不同的 CSV 格式（检测不同的分隔符、日期格式、借记/贷记记账规则）
2. **对交易进行分类**（结合关键字匹配）：
   - 日用百货 (Groceries)：walmart、costco、trader joe、whole foods 等
   - 外出就餐 (Dining)：restaurant、cafe、doordash、uber eats 等
   - 服务订阅 (Subscriptions)：netflix、spotify 以及每月固定扣减的重复费用
   - 交通出行 (Transport)：gas、uber、lyft、parking 等
   - （可根据账单实际内容灵活追加其他分类）
3. **生成图表**：
   - 月度消费支出趋势（折线图）
   - 消费品类百分比细分（饼图）
   - Top 10 最大消费商家（条形图）
4. **检测异常交易**：相比该商家的平均支出超过 2 倍的消费、新出现的定期扣费项目、以及疑似重复的交易（比如 3 天内出现金额一模一样的多笔支出）
5. **创建一个 HTML 仪表盘**，以便在文件浏览器中可以直接预览查看

确保采用规范的货币符号格式，且所有数值精确保留 2 位小数。
```
