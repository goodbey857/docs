---
sidebar_position: 200
title: "使用 Nginx 配置 HTTPS"
---


# 使用 Nginx 配置 HTTPS {#https-using-nginx}

确保您的用户与 Open WebUI 之间的通信安全是至关重要的。HTTPS (HyperText Transfer Protocol Secure) 对传输的数据进行加密，保护其免受窃听和篡改。通过配置 Nginx 作为反向代理 (reverse proxy)，您可以无缝地为 Open WebUI 部署添加 HTTPS，从而提高安全性和可信度。

本指南提供了三种设置 HTTPS 的方法：

- **自签名证书 (Self-Signed Certificates)**：适用于开发和内部使用，使用 Docker。
- **Let's Encrypt**：非常适合需要受信任 SSL 证书的生产环境，使用 Docker。
- **Windows+自签名证书**：针对 Windows 上开发和内部使用的简化说明，无需 Docker。

:::danger 重要提示：配置 WebSocket 连接的 CORS

WebSocket 连接中一个非常常见且难以调试的问题是跨源资源共享 (CORS) 策略配置错误。当在 Nginx Proxy Manager 等反向代理后运行 Open WebUI 时，您**必须**在 Open WebUI 配置中设置 `CORS_ALLOW_ORIGIN` 环境变量。

如果未设置此变量，将导致 WebSocket 连接失败，即使您已在 Nginx Proxy Manager 中启用了“Websockets 支持”。

### HTTP/2 与 WebSockets {#http2-and-websockets}

如果您在 Nginx 服务器上启用了 **HTTP/2**，请确保您与 Open WebUI 后端连接的代理配置仍然使用 **HTTP/1.1**。这至关重要，因为大多数 WebUI 功能（如流式传输和实时更新）都依赖 WebSocket，而在许多代理环境中，通过 HTTP/1.1 `Upgrade` 处理 WebSocket 比使用较新的 RFC 8441（基于 H2 的 WebSockets）更加稳定。

在您的 Nginx location 块中，请始终包含以下内容：
```nginx
proxy_http_version 1.1;
proxy_set_header Upgrade $http_upgrade;
proxy_set_header Connection "upgrade";
```

:::

:::danger 重要提示：为 SSE 流式传输禁用代理缓冲

**这是导致 Markdown 乱码和流式响应中断最常见的原因。**

当启用 Nginx 的 `proxy_buffering` 时（默认启用！），它会任意对 SSE 流重新分块。这会在分块边界处打断 Markdown 标记（例如，`**bold**` 变成了 `**` + `bold` + `**`），从而导致输出损坏，出现可见的 `##`、`**`，或遗漏单词。

**您必须在 Nginx location 块中包含以下指令：**

```nginx
# 关键设置：禁用 SSE 流式传输的缓冲
proxy_buffering off;
proxy_cache off;
```

**如果您遗漏此设置，可能会出现以下异常现象：**
- 出现裸露的 Markdown 标记（如 `##`, `**`, `###`）
- 粗体/标题标记显示不正确
- 响应中随机丢失单词或段落
- 禁用缓冲时流式传输完美运行，启用后则损坏

**额外好处：** 禁用缓冲还会使流式响应的渲染速度**明显变快**，因为内容会直接流向客户端，而无需经历 Nginx 的缓冲延迟。

:::

请选择最适合您的部署需求的方法。

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

import NginxProxyManager from '../tab-nginx/NginxProxyManager.md';
import SelfSigned from '../tab-nginx/SelfSigned.md';
import LetsEncrypt from '../tab-nginx/LetsEncrypt.md';
import Windows from '../tab-nginx/Windows.md';

<!-- markdownlint-disable-next-line MD033 -->
<Tabs>
  <TabItem value="NginxProxyManager" label="Nginx Proxy Manager">
    <NginxProxyManager />
  </TabItem>
  <TabItem value="letsencrypt" label="Let's Encrypt">
    <LetsEncrypt />
  </TabItem>
  <TabItem value="selfsigned" label="自签名证书">
    <SelfSigned />
  </TabItem>
  <TabItem value="windows" label="Windows">
    <Windows />
  </TabItem>
</Tabs>


## 完整优化的 Nginx 配置 {#complete-optimized-nginx-configuration}

本部分提供了一个开箱即用的 Nginx 配置，针对 Open WebUI 的流式传输、WebSocket 连接和高并发部署进行了优化。

### Upstream 配置 {#upstream-configuration}

定义一个具有 keepalive 连接的 upstream，以减少连接建立的开销：

```nginx
upstream openwebui {
    server 127.0.0.1:3000;
    keepalive 128;              # 持久连接
    keepalive_timeout 1800s;    # 30 分钟
    keepalive_requests 10000;
}
```

### 超时配置 {#timeout-configuration}

运行时间较长的 LLM 生成任务需要更长的超时时间：

```nginx
location /api/ {
    proxy_connect_timeout 1800;   # 30 分钟
    proxy_send_timeout 1800;
    proxy_read_timeout 1800;
}

# WebSocket 连接需要更长的超时时间
location ~ ^/(ws/|socket\.io/) {
    proxy_connect_timeout 86400;  # 24 小时
    proxy_send_timeout 86400;
    proxy_read_timeout 86400;
}
```

### 请求头和请求体大小限制 {#header-and-body-size-limits}

防止大请求或 OAuth 令牌导致的错误：

```nginx
# 写入 http {} 或 server {} 块中
client_max_body_size 100M;           # 大文件上传
proxy_buffer_size 128k;              # 大请求头（如 OAuth 令牌）
proxy_buffers 4 256k;
proxy_busy_buffers_size 256k;
large_client_header_buffers 4 32k;
```

### 常见的流式传输错误 {#common-streaming-mistakes}

| 设置 | 对流式传输的影响 |
|---------|---------------------|
| `gzip on` 伴随 `application/json` | 🔴 为了压缩而进行缓冲 |
| `proxy_buffering on` | 🔴 缓冲整个响应 |
| `proxy_request_buffering on` | 应该关闭 |
| `tcp_nodelay on` | 🔴 **最关键：** 禁用 Nagle 算法以立即发送数据包（防止 200ms 延迟） |
| `chunked_transfer_encoding on` | 🟡 可能会损坏 SSE |
| 在 `/api/` 上启用 `proxy_cache` | 🟡 增加额外开销 |
| `X-Accel-Buffering "yes"` | 为了额外安全起见，此标头应设置为 "no" |
| `HTTP/2` | 如果您遇到流式传输问题、卡顿，或在前端接收到最后一个分块之前流式传输就已结束，那么使用 HTTP 1.1 代替 HTTP/2 可能会有所帮助 |

### 完整示例配置 {#full-example-configuration}

```nginx
upstream openwebui {
    server 127.0.0.1:3000;
    keepalive 128;
    keepalive_timeout 1800s;
    keepalive_requests 10000;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    # SSL 配置...

    # 压缩 - 排除流式传输的内容类型
    gzip on;
    gzip_types text/plain text/css application/javascript image/svg+xml;
    # 绝对不要包含：application/json, text/event-stream

    # API 端点 - 流式传输优化
    location /api/ {
        proxy_pass http://openwebui;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # 关键设置：禁用流式传输的所有缓冲
        gzip off;
        proxy_buffering off;
        proxy_request_buffering off;
        proxy_cache off;
        tcp_nodelay on;
        add_header X-Accel-Buffering "no" always;
        add_header Cache-Control "no-store" always;

        # 针对 LLM 响应延长超时时间
        proxy_connect_timeout 1800;
        proxy_send_timeout 1800;
        proxy_read_timeout 1800;
    }

    # WebSocket 端点
    location ~ ^/(ws/|socket\.io/) {
        proxy_pass http://openwebui;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";

        gzip off;
        proxy_buffering off;
        proxy_cache off;

        # 针对持久连接使用 24 小时超时
        proxy_connect_timeout 86400;
        proxy_send_timeout 86400;
        proxy_read_timeout 86400;
    }

    # 静态资源 - 可以进行缓冲和缓存
    location /static/ {
        proxy_pass http://openwebui;
        proxy_buffering on;
        proxy_cache_valid 200 7d;
        add_header Cache-Control "public, max-age=604800, immutable";
    }

    # 默认路径
    location / {
        proxy_pass http://openwebui;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

---

## 缓存配置 {#caching-configuration}

合理的缓存可以通过减少后端负载并加快页面加载速度，显著提升 Open WebUI 的性能。本部分为希望实现服务器端和客户端缓存的高级用户提供指导。

### 缓存区域 {#cache-zones}

在 Nginx 的 `http` 块中定义缓存区域以存储缓存的响应：

```nginx
# 适用于页面和资源的基础缓存
proxy_cache_path /var/cache/nginx/openwebui levels=1:2 
    keys_zone=OPENWEBUI_CACHE:10m max_size=1g inactive=60m use_temp_path=off;

# 适用于头像图片的专用缓存（用户头像、模型头像）
proxy_cache_path /var/cache/nginx/openwebui_images levels=1:2 
    keys_zone=OPENWEBUI_IMAGES:10m max_size=2g inactive=7d use_temp_path=off;
```

:::note 创建缓存目录

在 Nginx 使用这些目录之前，您必须创建它们并设置正确的权限：

```bash
sudo mkdir -p /var/cache/nginx/openwebui /var/cache/nginx/openwebui_images
sudo chown -R www-data:www-data /var/cache/nginx
```

请将 `www-data` 替换为您的 Nginx 运行用户（通过 `ps aux | grep nginx` 查看）。常见的替代用户有：`nginx`、`nobody`。

:::

### 缓存哪些内容 {#what-to-cache}

| 内容类型 | 缓存时长 | 备注 |
|--------------|----------------|-------|
| 静态资源 (CSS, JS, 字体) | 7-30 天 | 对带有版本的资源使用 `immutable` |
| 用户/模型头像图片 | 1 天 | 权衡新鲜度与性能 |
| 静态文件 (`/static/`) | 7 天 | Favicon 图标、默认头像 |
| HTML 页面 | 5 分钟 | 带重新验证的短期缓存 |
| 上传的文件内容 | 1 天 | 用户上传的文件、生成的图像 |

### 绝对不能缓存的内容 {#what-to-never-cache}

:::danger 重要提示：绝对不能缓存身份验证相关内容

以下路径**绝对不能**被缓存，以防安全隐患和登录失败问题：

- `/api/v1/auths/` - 身份验证端点
- `/oauth/` - OAuth/SSO 回调
- `/api/`（通用） - 动态 API 响应
- `/ws/` - WebSocket 连接

请务必为身份验证端点包含以下指令：

```nginx
proxy_no_cache 1;
proxy_cache_bypass 1;
add_header Cache-Control "no-store, no-cache, must-revalidate";
```

:::

### 示例：图片缓存 {#example-image-caching}

用户头像和模型图标能从缓存中大为受益：

```nginx
# 用户和模型的头像图片
location ~ ^/api/v1/(users/[^/]+/profile/image|models/model/profile/image)$ {
    proxy_pass http://your_backend;
    
    proxy_cache OPENWEBUI_IMAGES;
    proxy_cache_valid 200 302 1d;
    proxy_cache_valid 404 1m;
    proxy_cache_use_stale error timeout updating http_500 http_502 http_503 http_504;
    proxy_cache_lock on;
    proxy_cache_key "$request_uri$is_args$args";
    
    # 即使后端未设置缓存标头，也强制缓存
    proxy_ignore_headers Cache-Control Expires Set-Cookie;
    proxy_hide_header Set-Cookie;
    
    # 客户端缓存
    add_header Cache-Control "public, max-age=86400, stale-while-revalidate=604800" always;
    add_header X-Cache-Status $upstream_cache_status always;
    
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

### 示例：静态资源缓存 {#example-static-asset-caching}

```nginx
location ~* \.(css|js|jpg|jpeg|png|gif|ico|svg|woff|woff2|ttf|otf|eot)$ {
    proxy_pass http://your_backend;
    
    proxy_cache OPENWEBUI_CACHE;
    proxy_cache_valid 200 302 60m;
    proxy_cache_valid 404 1m;
    proxy_cache_use_stale error timeout updating http_500 http_502 http_503 http_504;
    proxy_cache_lock on;
    
    add_header Cache-Control "public, max-age=2592000";  # 30 天
    add_header X-Cache-Status $upstream_cache_status;
    
    etag on;
    if_modified_since exact;
}
```

### 缓存调试 {#cache-debugging}

添加 `X-Cache-Status` 标头以验证缓存是否正常工作：

```nginx
add_header X-Cache-Status $upstream_cache_status always;
```

在浏览器的开发者工具中检查该标头：
- `HIT` - 从缓存中提供服务
- `MISS` - 从后端获取，现在已缓存
- `EXPIRED` - 缓存已过期，已刷新
- `BYPASS` - 故意跳过缓存

### 权衡与取舍 {#trade-offs}

:::warning 缓存失效处理

如果积极地进行图片缓存，用户在修改头像后可能不会立即看到更新。您可以考虑：

- **较短的缓存时长**（例如 1 小时），如果用户频繁更新图片
- **较长的缓存时长**（例如 1 天），以在稳定的部署中获得更好的性能
- 可通过以下命令手动清除缓存：`rm -rf /var/cache/nginx/openwebui_images/*`

:::

---

## 后续步骤 {#next-steps}

设置 HTTPS 后，可通过以下方式安全地访问 Open WebUI：

- [https://localhost](https://localhost)

如果您使用的是域名，请确保您的 DNS 记录已正确配置。对于生产环境，推荐使用 Let's Encrypt 获取可信的 SSL 证书。

---
