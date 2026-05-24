---
sidebar_position: 2
title: "使用 ngrok 配置 HTTPS"
---

# 使用 ngrok 配置 HTTPS {#https-using-ngrok}

**为您的本地 Open WebUI 提供即时公共 HTTPS。零配置，零开放端口。**

ngrok 可以在公共 URL 与您的本地机器之间创建一条安全的隧道。这是为开发、演示或测试需要安全上下文（如语音通话）的功能而让 HTTPS 快速运行起来的最快方式。

:::tip 何时使用 ngrok
ngrok 是**开发和测试**的理想选择。对于生产环境部署，建议使用 [Nginx](/reference/https/nginx) 或 [Caddy](/reference/https/caddy) 等反向代理，或使用 [Cloudflare Tunnel](/reference/https/cloudflare-tunnel) 获得零信任访问。
:::

---

## 前提条件 {#prerequisites}

| 要求 | 细节 |
| :--- | :--- |
| **Open WebUI** | 本地运行于端口 `8080`（默认） |
| **ngrok 账号** | 免费注册于 [ngrok.com](https://ngrok.com)，提供稳定的授权 Token (authtoken) |

---

## 1. 安装 ngrok {#1-install-ngrok}

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

<Tabs>
  <TabItem value="mac" label="macOS" default>

```bash
brew install ngrok
```

  </TabItem>
  <TabItem value="linux" label="Linux">

```bash
curl -sSL https://ngrok-agent.s3.amazonaws.com/ngrok-v3-stable-linux-amd64.tgz \
  | sudo tar xz -C /usr/local/bin
```

  </TabItem>
  <TabItem value="windows" label="Windows">

```powershell
choco install ngrok
```

或者直接从 [ngrok.com/download](https://ngrok.com/download) 下载。

  </TabItem>
</Tabs>

## 2. 身份验证 {#2-authenticate}

```bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

在 [dashboard.ngrok.com/get-started/your-authtoken](https://dashboard.ngrok.com/get-started/your-authtoken) 查找您的授权 Token。

## 3. 启动隧道 {#3-start-the-tunnel}

```bash
ngrok http 8080
```

ngrok 将输出一个公共 URL，形如：

```text
Forwarding  https://a1b2-203-0-113-42.ngrok-free.app → http://localhost:8080
```

在浏览器中打开该 `https://` URL 即可。设置完成。

---

## 配置 Open WebUI {#configure-open-webui}

设置 `WEBUI_URL` 以确保 OAuth 回调和内部链接可以正确解析：

```bash
docker run -d \
  -p 8080:8080 \
  -e WEBUI_URL=https://a1b2-203-0-113-42.ngrok-free.app \
  -v open-webui:/app/backend/data \
  --name open-webui \
  ghcr.io/open-webui/open-webui:main
```

:::warning
ngrok 免费版 URL 在每次重启隧道时都会改变。请相应地更新 `WEBUI_URL`，或者使用（付费的）[ngrok 自定义域名](https://ngrok.com/docs/guides/how-to-set-up-a-custom-domain/) 获得一个固定的 URL。
:::

---

## 自定义域名（可选） {#custom-domain-optional}

使用付费的 ngrok 方案可以申请一个固定的子域名，使得您的 URL 永远不会改变：

```bash
ngrok http 8080 --url=your-name.ngrok-free.app
```

这给您提供了一个永久的 URL，您只需在 `WEBUI_URL` 中设置一次即可一劳永逸。

---

## 快速参考 {#quick-reference}

| 操作/内容 | 命令 / 数值 |
| :--- | :--- |
| 启动隧道 | `ngrok http 8080` |
| 自定义域名 | `ngrok http 8080 --url=your-name.ngrok-free.app` |
| 控制面板 | [dashboard.ngrok.com](https://dashboard.ngrok.com) |
| 流量监控检查 | `http://localhost:4040`（ngrok 本地控制台） |
| 设置 CORS 源 | `CORS_ALLOW_ORIGIN=https://your-name.ngrok-free.app` |

---

## 局限性 {#limitations}

| 关注点 | 细节 |
| :--- | :--- |
| **免费版 URL 轮换** | 每次重启隧道时 URL 都会改变，除非您使用自定义域名 |
| **过渡警告页面** | 免费版在首次访问时会显示一个 ngrok 的过渡引导页 |
| **非生产环境设计** | ngrok 会增加网络延迟且存在单点故障风险；建议在生产环境使用反向代理或 Cloudflare Tunnel |
| **速率限制** | 免费版有连接速率限制；付费计划则移除了这些限制 |
