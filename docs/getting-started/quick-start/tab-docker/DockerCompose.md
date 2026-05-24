# Docker Compose 安装 {#docker-compose-setup}

使用 Docker Compose 可以简化多容器 Docker 应用程序的管理。

Docker Compose 需要额外的安装包 `docker-compose-v2`。

:::warning 警告
较旧的 Docker Compose 教程可能会参考版本 1 的语法，该语法使用类似于 `docker-compose build` 的命令。请确保使用版本 2 的语法，即使用 `docker compose build` 这样的命令（注意是空格而不是连字符）。
:::

## docker-compose-v2 示例 {#example-docker-composeyml}

这里有一个使用 Docker Compose 配置安装 Open WebUI 的示例文件：

```yaml
services:
  openwebui:
    image: ghcr.io/open-webui/open-webui:main
    ports:
      - "3000:8080"
    volumes:
      - open-webui:/app/backend/data
volumes:
  open-webui:
```

### 使用 Slim 镜像 {#using-slim-images}

对于存储空间或带宽有限的环境，您可以使用不包含预打包模型的 slim 镜像变体：

```yaml
services:
  openwebui:
    image: ghcr.io/open-webui/open-webui:main-slim
    ports:
      - "3000:8080"
    volumes:
      - open-webui:/app/backend/data
volumes:
  open-webui:
```

:::note 说明
Slim 镜像将在首次使用时下载必需的模型（如 Whisper、向量化模型），这可能会导致较长的首次启动时间，但会显著减小镜像大小。
:::

## 启动服务 {#starting-the-services}

要启动您的服务，请运行以下命令：

```bash
docker compose up -d
```

## 助手脚本 {#helper-script}

代码库中包含一个名为 `run-compose.sh` 的实用助手脚本。该脚本可以协助您选择在部署中包含哪些 Docker Compose 文件，从而简化配置流程。

---

:::note 说明
若要获取 Nvidia GPU 支持，请将镜像从 `ghcr.io/open-webui/open-webui:main` 更改为 `ghcr.io/open-webui/open-webui:cuda`，并在 `docker-compose.yml` 文件的服务定义中添加以下内容：
:::

```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: all
          capabilities: [gpu]
```

此配置可确保您的应用程序在 GPU 资源可用时能够加以利用。

## 卸载 {#uninstall}

若要卸载以 Docker Compose 运行的 Open WebUI，请遵循以下步骤：

1.  **停止并移除服务：**
    在包含 `docker-compose.yml` 文件的目录中运行以下命令：
    ```bash
    docker compose down
    ```

2.  **移除卷（可选，警告：这会删除所有数据）：**
    如果您希望完全删除您的数据（对话、设置等）：
    ```bash
    docker compose down -v
    ```
    或者手动删除：
    ```bash
    docker volume rm <your_project_name>_open-webui
    ```

3.  **移除镜像（可选）：**
    ```bash
    docker rmi ghcr.io/open-webui/open-webui:main
    ```
