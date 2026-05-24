---
sidebar_position: 9
title: "追问建议"
---

# 追问建议 {#follow-up-prompts}

Open WebUI 可以在模型每次回复后自动生成后续问题建议。这些建议会以可点击的标签形式显示在回复下方，帮助您进一步深入探讨主题，而无需手动键入新的 Prompt。

## 设置 {#settings}

在 **设置 > 界面**（Settings > Interface）的 **对话（Chat）** 部分配置追问建议的行为：

### 自动生成追问建议 {#follow-up-auto-generation}

**默认值：开启（On）**

模型每次回复后自动生成后续问题建议。这些建议由 [task model](/reference/env-configuration#task_model) 根据对话上下文生成。

- **开启（On）**：每次模型回复后都会生成追问建议
- **关闭（Off）**：不生成任何追问建议

### 在对话中保留追问建议 {#keep-follow-up-prompts-in-chat}

**默认值：关闭（Off）**

默认情况下，追问建议仅出现在最新一条消息中，并且在您继续对话时会自动消失。

- **开启（On）**：保留追问建议，并在对话历史中的所有消息下方保持可见
- **关闭（Off）**：仅最新一条消息显示追问建议

:::tip 知识探索的完美搭档
在探索知识库时，启用此设置非常有用。您可以查看到之前所有回复的追问建议，便于重新访问和探索信息的其他路径。
:::

### 将追问建议填入输入框 {#insert-follow-up-prompt-to-input}

**默认值：关闭（Off）**

控制点击追问建议时的交互行为。

- **开启（On）**：点击追问建议会将文本填入输入框中，让您可以在发送前进行编辑
- **关闭（Off）**：点击追问建议会将其作为下一条消息立即发送

## 重新生成追问建议 {#regenerating-follow-ups}

如果您想为特定回复重新生成追问建议，可以使用社区提供的 [Regenerate Follow-ups](https://openwebui.com/posts/9b5ac6d6-dfd6-4cad-bc1d-5518b138f22d) 操作按钮。
