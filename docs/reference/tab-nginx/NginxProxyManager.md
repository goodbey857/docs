### Nginx Proxy Manager {#nginx-proxy-manager}

Nginx Proxy Manager (NPM) 允许您轻松管理反向代理，并使用 Let's Encrypt 的有效 SSL 证书保护像 Open WebUI 这样的本地应用程序。

这种设置启用了 HTTPS 访问，由于安全要求的限制，这对于在许多移动浏览器上使用语音输入功能是必需的，且无需将应用程序的具体端口直接暴露到互联网。

#### 前提条件 {#prerequisites}

- 一台运行着 Docker 且 open-webui 容器正在运行的本地服务器。
- 一个域名（免费的如 DuckDNS，或付费的如 Namecheap/GoDaddy）。
- 具备 Docker 和 DNS 配置的基础知识。

#### Nginx Proxy Manager 操作步骤 {#nginx-proxy-manager-steps}

1. **为 Nginx 文件创建目录：**

    ```bash
    mkdir ~/nginx_config
    cd ~/nginx_config
    ```

2. **使用 Docker 安装 Nginx Proxy Manager：**

    ```bash
    nano docker-compose.yml
    ```

    ```yaml
    services:
      app:
        image: 'jc21/nginx-proxy-manager:latest'
        restart: unless-stopped
        ports:
          - '80:80'
          - '81:81'
          - '443:443'
        volumes:
          - ./data:/data
          - ./letsencrypt:/etc/letsencrypt
    ```

    运行容器：

    ```bash
    docker-compose up -d
    ```

3. **配置 DNS 和域名：**

    - 登录您的域名提供商（如 DuckDNS）并创建一个域名。
    - 将该域名指向您代理服务器的本地 IP 地址（例如：192.168.0.6）。
    - 如果使用 DuckDNS，请从其控制面板获取一个 API Token。

###### 这是一个在 https://www.duckdns.org/domains 中操作的简单示例

4. **设置 SSL 证书：**

    - 通过 http://server_ip:81 访问 Nginx Proxy Manager。例如：`192.168.0.6:81`
    - 使用默认凭据（admin@example.com / changeme）进行登录。按要求修改默认凭据。
    - 前往 SSL Certificates → Add SSL Certificate → Let's Encrypt。
    - 输入您的电子邮箱以及从 DuckDNS 获取的域名。一个域名包含星号，另一个不包含。例如：`*.hello.duckdns.org` 和 `hello.duckdns.org`。
    - 选择 Use a DNS challenge（使用 DNS 挑战验证），选择 DuckDNS，然后粘贴您的 API Token。例如：
    ```dns_duckdns_token=f4e2a1b9-c78d-e593-b0d7-67f2e1c9a5b8```
    - 同意 Let's Encrypt 的条款并保存。**如有必要**，可更改 DNS 传播时间（例如 120 秒）。

5. **创建 Proxy Hosts：**

    - 对于每个服务（例如 openwebui、nextcloud），前往 Hosts → Proxy Hosts → Add Proxy Host。
    - 填写域名（例如：`openwebui.hello.duckdns.org`）。
    - 将 Scheme（协议）设置为 HTTP（默认），启用 `Websockets support`，并指向您的 Docker IP（如果运行 open-webui 的 Docker 容器与 Nginx Manager 位于同一台电脑上，这将与之前的 IP 相同（例如：`192.168.0.6`））。
    - 选择之前生成的 SSL 证书，启用 Force SSL（强制 SSL），并启用 HTTP/2。

:::danger 重要提示：配置 WebSocket 连接的 CORS

WebSocket 连接中一个非常常见且难以调试的问题是跨源资源共享 (CORS) 策略配置错误。当在 Nginx Proxy Manager 等反向代理后运行 Open WebUI 时，您**必须**在 Open WebUI 配置中设置 `CORS_ALLOW_ORIGIN` 环境变量。

如果未设置此变量，将导致 WebSocket 连接失败，即使您已在 Nginx Proxy Manager 中启用了“Websockets 支持”。

:::

:::danger 重要提示：为流式传输禁用代理缓冲

**这是导致 Markdown 乱码和流式响应中断最常见的原因。**

在 Nginx Proxy Manager 中，前往您的 proxy host → **Advanced**（高级）标签页 → 并在 **Custom Nginx Configuration**（自定义 Nginx 配置）字段中添加以下指令：

```nginx
proxy_buffering off;
proxy_cache off;
```

如果不配置此项，Nginx 会对 SSE 流重新分块，从而破坏 Markdown 格式（出现可见的 `##`、`**` 以及遗漏单词）。禁用缓冲同时也会使流式响应的速度明显变快。

:::

:::tip 针对超长 LLM 响应延长超时时间

耗时较长的 LLM 生成任务（如处理复杂任务时可能需要 30 分钟以上）可能会超出默认的 60 秒超时时间。请在 **Advanced** 标签页 → **Custom Nginx Configuration** 中添加以下指令：

```nginx
proxy_read_timeout 1800;
proxy_send_timeout 1800;
proxy_connect_timeout 1800;
```

这会将超时时间设置为 30 分钟。您可以根据自身使用场景进行调整。

:::

:::tip 缓存最佳实践

虽然 Nginx Proxy Manager 会自动处理大部分配置，但请注意：

- 为了提升性能，默认会缓存**静态资源**（CSS, JS, 图片）
- **身份验证端点**绝对不应该被缓存
- 如果您在 NPM 的 "Advanced" 标签页中添加了自定义缓存规则，请确保排除以下路径：`/api/`、`/auth/`、`/signup/`、`/signin/`、`/sso/`、`/admin/`、`/signout/`、`/oauth/`、`/login/` 以及 `/logout/`。

NPM 的默认配置会正确处理这些内容 —— 除非您非常清楚自己在做什么，否则请不要轻易修改缓存配置。

:::

**示例：**
如果您通过 `https://openwebui.hello.duckdns.org` 访问您的 Web UI，您必须设置：

```bash
CORS_ALLOW_ORIGIN="https://openwebui.hello.duckdns.org"
```

您还可以提供以分号分隔的允许域名列表。**请勿跳过此步骤。**

:::

6. **在 open-webui 中配置您的 URL（否则会遇到 HTTPS 错误）：**

- 前往您的 open-webui → 管理面板 → 设置 → 通用
- 在 **Webhook URL** 文本框中，输入您将通过 Nginx 反向代理连接到 open-webui 的 URL。例如：`hello.duckdns.org`（对于此项不是必填项）或 `openwebui.hello.duckdns.org`（对于此项是必填项）。

#### 访问 WebUI {#access-the-webui}

通过 HTTPS 在 `hello.duckdns.org` 或 `openwebui.hello.duckdns.org`（取决于您的设置方式）访问 Open WebUI。

:::note
防火墙注意事项：请注意，本地防火墙软件（如 Portmaster）可能会阻止 Docker 内部网络流量或所需的端口。如果您遇到问题，请检查您的防火墙规则，确保允许此配置所需的必要通信。
:::
