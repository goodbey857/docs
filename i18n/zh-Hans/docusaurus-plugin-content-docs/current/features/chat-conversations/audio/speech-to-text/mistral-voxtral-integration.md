---
sidebar_position: 2
title: "Mistral Voxtral STT"
---

# 使用 Mistral Voxtral 进行语音转文本 {#using-mistral-voxtral-for-speech-to-text}

本指南介绍如何在 Open WebUI 中使用 Mistral 的 Voxtral 模型进行语音转文本 (STT)。Voxtral 是 Mistral 的语音转文本模型，可提供高精度的音频转录服务。

:::tip 正在寻找 TTS？
请参阅配套指南：[使用 Mistral 进行文本转语音](/features/chat-conversations/audio/text-to-speech/mistral-tts-integration)
:::

## 要求 {#requirements}

- Mistral API Key
- 已安装并运行的 Open WebUI

## 快速设置 (UI) {#quick-setup-ui}

1. 点击您的**头像图标**（左下角）
2. 选择 **管理员面板 (Admin Panel)**
3. 点击 **设置 (Settings)** → **音频 (Audio)** 选项卡
4. 配置以下内容：

| 设置 | 值 |
|---------|-------|
| **语音转文本引擎 (Speech-to-Text Engine)** | `MistralAI` |
| **API Key** | 您的 Mistral API Key |
| **STT 模型 (STT Model)** | `voxtral-mini-latest`（或留空以使用默认模型） |

5. 点击**保存**

## 可用模型 {#available-models}

| 模型 | 描述 |
|-------|-------------|
| `voxtral-mini-latest` | 默认转录模型（推荐） |

## 环境变量设置 {#environment-variables-setup}

如果您更倾向于通过环境变量进行配置：

```yaml
services:
  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    environment:
      - AUDIO_STT_ENGINE=mistral
      - AUDIO_STT_MISTRAL_API_KEY=your-mistral-api-key
      - AUDIO_STT_MODEL=voxtral-mini-latest
    # ... 其他配置
```

### 所有 Mistral STT 环境变量 {#all-mistral-stt-environment-variables}

| 变量 | 描述 | 默认值 |
|----------|-------------|---------|
| `AUDIO_STT_ENGINE` | 设置为 `mistral` | 空（使用本地 Whisper） |
| `AUDIO_STT_MISTRAL_API_KEY` | 您的 Mistral API Key | 空 |
| `AUDIO_STT_MISTRAL_API_BASE_URL` | Mistral API Base URL | `https://api.mistral.ai/v1` |
| `AUDIO_STT_MISTRAL_USE_CHAT_COMPLETIONS` | 使用 Chat Completions 端点 | `false` |
| `AUDIO_STT_MODEL` | STT 模型 | `voxtral-mini-latest` |

## 转录方法 {#transcription-methods}

Mistral 支持两种转录方法：

### 标准转录（默认） {#standard-transcription-default}
使用专用的转录端点。这是推荐的方法。

### Chat Completions 方法 {#chat-completions-method}
设置 `AUDIO_STT_MISTRAL_USE_CHAT_COMPLETIONS=true` 可以使用 Mistral 的 Chat Completions API 进行转录。此方法：
- 需要 mp3 或 wav 格式的音频（系统会尝试自动转换）
- 可能提供与标准端点不同的转录结果

## 使用 STT {#using-stt}

1. 点击聊天输入框中的**麦克风图标**
2. 说话输入您的消息
3. 再次点击麦克风，或等待静音检测自动停止
4. 您的语音将被转录并显示在输入框中

## 支持的音频格式 {#supported-audio-formats}

Voxtral 接受常见的音频格式。系统默认接受 `audio/*` 和 `video/webm`。

如果使用 Chat Completions 方法，音频会自动转换为 mp3。

## 故障排除 {#troubleshooting}

### API Key 错误 {#api-key-errors}

如果您看到“需要 Mistral API Key”：
1. 验证您的 API Key 是否输入正确
2. 检查 API Key 是否已过期
3. 确保您的 Mistral 账户拥有 API 访问权限

### 转录无法工作 {#transcription-not-working}

1. 检查容器日志：`docker logs open-webui -f`
2. 验证 STT 引擎是否设置为 `MistralAI`
3. 尝试使用标准转录方法（禁用 Chat Completions）

### 音频格式问题 {#audio-format-issues}

如果使用 Chat Completions 方法且音频转换失败：
- 确保容器中已安装 FFmpeg
- 尝试以不同格式（wav 或 mp3）进行录音
- 切换回标准转录方法

有关更多故障排除信息，请参阅 [音频故障排除指南](/troubleshooting/audio)。

## 与其他 STT 选项的对比 {#comparison-with-other-stt-options}

| 特性 | Mistral Voxtral | OpenAI Whisper | 本地 Whisper |
|---------|-----------------|----------------|---------------|
| **成本** | 按分钟计费 | 按分钟计费 | 免费 |
| **隐私** | 音频发送到 Mistral | 音频发送到 OpenAI | 音频保留在本地 |
| **模型选项** | voxtral-mini-latest | whisper-1 | tiny → large |
| **需要 GPU** | 不需要 | 不需要 | 推荐 |

## 成本考量 {#cost-considerations}

Mistral 收取每分钟音频的 STT 费用。请查看 [Mistral 定价页面](https://mistral.ai/products/la-plateforme#pricing) 了解当前价格。

:::tip
如需免费 STT，请使用 **本地 Whisper**（默认）或浏览器的 **Web API** 进行基础转录。
:::
