## 前置条件 {#prerequisites}

- 已安装并正在运行 [Docker Engine](https://docs.docker.com/engine/install/)
- Open WebUI 正在运行（或准备一同部署）
- [Open WebUI 企业版许可证](https://openwebui.com/enterprise)（生产环境部署必需）

## 使用 Docker Compose 快速开始 {#quick-start-with-docker-compose}

本 Compose 文件将 Open WebUI 和 Terminals 编排器部署在一起。

```yaml
services:
  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    ports:
      - "3000:8080"
    environment:
      - >-
        TERMINAL_SERVER_CONNECTIONS=[{
          "id": "terminals",
          "name": "Terminals",
          "enabled": true,
          "url": "http://terminals:3000",
          "key": "${TERMINALS_API_KEY}",
          "auth_type": "bearer",
          "config": {
            "access_grants": [{
              "principal_type": "user",
              "principal_id": "*",
              "permission": "read"
            }]
          }
        }]
    volumes:
      - open-webui:/app/backend/data
    networks:
      - webui
    depends_on:
      - terminals

  terminals:
    image: ghcr.io/open-webui/terminals:latest
    environment:
      - TERMINALS_BACKEND=docker
      - TERMINALS_API_KEY=${TERMINALS_API_KEY}
      - TERMINALS_IMAGE=ghcr.io/open-webui/open-terminal:latest
      - TERMINALS_NETWORK=open-webui-network
      - TERMINALS_IDLE_TIMEOUT_MINUTES=30
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
      - terminals-data:/app/data
    networks:
      - webui

volumes:
  open-webui:
  terminals-data:

networks:
  webui:
    name: open-webui-network
```

在您的 Compose 文件旁边的 `.env` 文件中设置共享 API 密钥：

```env
TERMINALS_API_KEY=change-me-to-a-strong-random-value
```

然后启动所有服务：

```bash
docker compose up -d
```

Open WebUI 将可在 `http://localhost:3000` 访问。当任何用户激活终端时，编排器将自动配置其专属的容器。

:::warning Docker 套接字（socket）访问
编排器需要访问 Docker 套接字（`/var/run/docker.sock`）来管理容器。在生产环境中，建议使用诸如 [Tecnativa/docker-socket-proxy](https://github.com/Tecnativa/docker-socket-proxy) 之类的 Docker 套接字代理，以限制其能够发起的 API 调用。
:::

---

<details>
<summary>配置参考</summary>

| 变量 | 默认值 | 描述 |
| :--- | :--- | :--- |
| `TERMINALS_BACKEND` | `docker` | 后端类型。在此部署模式下设置为 `docker`。 |
| `TERMINALS_API_KEY` | (空) | 用于对来自 Open WebUI 的请求进行身份验证的共享密钥。必需。 |
| `TERMINALS_IMAGE` | `ghcr.io/open-webui/open-terminal:latest` | 用户终端的默认容器镜像。 |
| `TERMINALS_PORT` | `3000` | 编排器监听的端口。 |
| `TERMINALS_HOST` | `0.0.0.0` | 编排器绑定的地址。 |
| `TERMINALS_NETWORK` | (空) | 用户容器的 Docker 网络。设置后，容器之间可以通过服务名称进行通信。 |
| `TERMINALS_DOCKER_HOST` | `127.0.0.1` | 已发布容器端口的地址。仅在未设置 `TERMINALS_NETWORK` 时有用。 |
| `TERMINALS_DATA_DIR` | `data/terminals` | 存放每个用户工作区数据的宿主机目录。 |
| `TERMINALS_IDLE_TIMEOUT_MINUTES` | `0` (已禁用) | 容器被停止前的无活动空闲时间（分钟）。通常设置为 `30`。 |
| `TERMINALS_MAX_CPU` | (空) | 用户容器的 CPU 限制（例如，`2`）。 |
| `TERMINALS_MAX_MEMORY` | (空) | 用户容器的内存限制（例如，`4Gi`）。 |
| `TERMINALS_OPEN_WEBUI_URL` | (空) | 如果设置，则对该 Open WebUI 实例验证传入的 JWT，而不是使用 `TERMINALS_API_KEY`。 |

</details>

---

<details>
<summary>容器生命周期详情</summary>

**命名。** 容器被命名为 `terminals-{policy_id}-{user_id}`，从而极易通过 `docker ps --filter "label=managed-by=terminals"` 来进行过滤筛选。

**健康检查。** 创建容器后，编排器会轮询轮查其 `/health` 端点，直到返回 HTTP 200（最多等待 15 秒）。只有在通过后，它才开始代理流量。

**状态协调（Reconciliation）。** 如果编排器重启，它会通过标签重新发现已存在且正在运行的容器，并从容器配置中恢复其 API 密钥。这可以防止创建重复的容器。

**冲突处理。** 如果已存在具有相同名称的容器（例如，由于之前清理失败），编排器会强制移除旧容器并尝试重新创建，最多重试 3 次。

</details>

---

## 局限性 {#limitations}

- **单主机**。所有用户容器运行在单个 Docker 主机上。对于高可用性需求或更大型的团队，请使用 Kubernetes Operator 后端。
- **无内置高可用（HA）**。如果编排器宕机，处于活动状态的终端会话会被中断（但容器会保持运行，且在编排器重启后会被状态协调恢复）。
- **需要 Docker 套接字**。编排器需要访问 Docker 套接字来管理容器。
