### 在 Windows 上无需 Docker 使用自签名证书和 Nginx {#using-a-self-signed-certificate-and-nginx-on-windows-without-docker}

对于基础的内部/开发部署，您可以使用 Nginx 和自签名证书将 Open WebUI 代理到 HTTPS，这允许在局域网 (LAN) 内使用麦克风输入等功能。（默认情况下，大多数浏览器不允许在不安全的非 localhost URL 上使用麦克风输入）。

本指南假设您是使用 `pip` 安装 Open WebUI，并且正在通过 `open-webui serve` 运行它。

#### 步骤 1：安装 OpenSSL 以进行证书生成 {#step-1-installing-openssl-for-certificate-generation}

您首先需要安装 OpenSSL。

您可以从 [Shining Light Productions (SLP)](https://slproweb.com/) 网站下载并安装预编译的二进制文件。

或者，如果您安装了 [Chocolatey](https://chocolatey.org/)，可以使用它快速安装 OpenSSL：

1. 打开命令提示符或 PowerShell。
2. 运行以下命令安装 OpenSSL：

   ```powershell
   choco install openssl -y
   ```

---

### **验证安装** {#verify-installation}

安装完成后，打开命令提示符并输入：

```bash
openssl version
```

如果它显示了 OpenSSL 版本信息（例如 `OpenSSL 3.x.x ...`），则说明已成功安装。

#### 步骤 2：安装 Nginx {#step-2-installing-nginx}

从 [nginx.org](https://nginx.org) 下载官方适用于 Windows 的 Nginx，或使用像 Chocolatey 这样的包管理器。
将下载的 ZIP 文件解压到一个目录（例如 `C:\nginx`）。

#### 步骤 3：生成证书 {#step-3-generate-certificate}

运行以下命令：

```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout nginx.key -out nginx.crt
```

将生成的 `nginx.key` 和 `nginx.crt` 文件移至您喜欢的文件夹中，或移至 `C:\nginx` 目录下。

#### 步骤 4：配置 Nginx {#step-4-configure-nginx}

在文本编辑器中打开 `C:\nginx\conf\nginx.conf`。

如果您希望在本地局域网 (LAN) 内访问 Open WebUI，请确保使用 `ipconfig` 命令记录下您的局域网 IP 地址，例如 `192.168.1.15`。

如下进行配置：

```nginx
#user  nobody;
worker_processes  1;

#error_log  logs/error.log;
#error_log  logs/error.log  notice;
#error_log  logs/error.log  info;

#pid        logs/nginx.pid;

events {
    worker_connections  1024;
}

http {
    include       mime.types;
    default_type  application/octet-stream;

    sendfile        on;
    keepalive_timeout  120;

    map $http_upgrade $connection_upgrade {
        default upgrade;
        ''      close;
    }

    server {
        listen 80;
        server_name 192.168.1.15;

        return 301 https://$host$request_uri;
    }

    server {
        listen 443 ssl;
        server_name 192.168.1.15;

        ssl_certificate C:\\nginx\\nginx.crt;
        ssl_certificate_key C:\\nginx\\nginx.key;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
        ssl_prefer_server_ciphers on;

        location ~* ^/(auth|api|oauth|admin|signin|signup|signout|login|logout|sso)/ {
            proxy_pass http://localhost:8080;

            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection $connection_upgrade;

            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            proxy_buffering off;
            proxy_cache off;
            client_max_body_size 20M;
            proxy_read_timeout 10m;

            add_header Cache-Control "no-store, no-cache, must-revalidate" always;
            expires -1;
        }

        # 用户头像和模型图片 - 缓存以提升性能
        location ~ ^/api/v1/(users/[^/]+/profile/image|models/model/profile/image)$ {
            proxy_pass http://localhost:8080;
            proxy_http_version 1.1;
            proxy_set_header Host $host;

            # 缓存图片 1 天
            expires 1d;
            add_header Cache-Control "public, max-age=86400";
        }

        location ~* \.(css|jpg|jpeg|png|gif|ico|svg|woff|woff2|ttf|eot)$ {
            proxy_pass http://localhost:8080;
            proxy_http_version 1.1;
            proxy_set_header Host $host;
            
            # 缓存静态资源 7 天
            expires 7d;
            add_header Cache-Control "public, immutable";
        }

        location / {
            proxy_pass http://localhost:8080;

            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection $connection_upgrade;

            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            proxy_buffering off;
            proxy_cache off;
            client_max_body_size 20M;
            
            # 针对较长 LLM 生成时间延长超时时间（30 分钟）
            proxy_read_timeout 1800;
            proxy_send_timeout 1800;
            proxy_connect_timeout 1800;

            add_header Cache-Control "public, max-age=300, must-revalidate";
        }
    }
}
```

保存文件，并运行 `nginx -t` 检查配置是否无错误或语法问题。取决于您的安装方式，您可能需要先 `cd C:\nginx`。

通过运行 `nginx` 来启动 Nginx 服务。如果 Nginx 服务已经启动，您可以通过运行 `nginx -s reload` 来重新加载新配置。

---

现在，您应该能够通过 `https://192.168.1.15`（或您自己的局域网 IP 地址）访问 Open WebUI。根据实际需要，确保在 Windows 防火墙中允许相关访问。
