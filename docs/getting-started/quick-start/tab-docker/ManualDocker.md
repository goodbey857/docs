## 使用 Docker 快速开始 {#quick-start-with-docker}

:::info
需要 **WebSocket** 支持。请确保您的网络配置允许 WebSocket 连接。
:::

:::tip Docker Hub 现已可用
Open WebUI 镜像同时发布在**两个**镜像托管服务中：
- **GitHub Container Registry:** `ghcr.io/open-webui/open-webui`
- **Docker Hub:** `openwebui/open-webui`

两者包含完全相同的镜像。在下方的任何命令中，您都可以将 `ghcr.io/open-webui/open-webui` 替换为 `openwebui/open-webui`。
:::

### 1. 拉取镜像 {#1-pull-the-image}

```bash
docker pull ghcr.io/open-webui/open-webui:main
```

### 2. 运行容器 {#2-run-the-container}

```bash
docker run -d -p 3000:8080 -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
```

| 参数 | 用途 |
|------|---------|
| `-v open-webui:/app/backend/data` | 持久化存储。防止容器重启时数据丢失。 |
| `-p 3000:8080` | 将 UI 界面映射到您机器的 3000 端口。 |

### 3. 打开 UI 界面 {#3-open-the-ui}

访问 [http://localhost:3000](http://localhost:3000)。

---

## 镜像变体 {#image-variants}

| 标签 (Tag) | 适用场景 |
|-----|----------|
| `:main` | 标准镜像 (推荐) |
| `:main-slim` | 较小的镜像，会在首次使用时下载 Whisper 和嵌入（embedding）模型 |
| `:cuda` | 支持 Nvidia GPU (需要在 `docker run` 命令中添加 `--gpus all` 参数) |
| `:ollama` | 将 Ollama 打包集成在容器中以实现全功能合一的配置 |

### 特定发布版本 {#specific-release-versions}

对于生产环境，我们建议锁定到特定的版本，而不是使用浮动的镜像标签：

```bash
docker pull ghcr.io/open-webui/open-webui:v0.9.5
docker pull ghcr.io/open-webui/open-webui:v0.9.5-cuda
docker pull ghcr.io/open-webui/open-webui:v0.9.5-ollama
```

---

## 常见配置 {#common-configurations}

### GPU 支持 (Nvidia) {#gpu-support-nvidia}

```bash
docker run -d -p 3000:8080 --gpus all -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:cuda
```

### 与 Ollama 打包 {#bundled-with-ollama}

在一个容器中同时集成 Open WebUI 和 Ollama：

**使用 GPU：**
```bash
docker run -d -p 3000:8080 --gpus=all -v ollama:/root/.ollama -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:ollama
```

**仅使用 CPU：**
```bash
docker run -d -p 3000:8080 -v ollama:/root/.ollama -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:ollama
```

### 连接到其他服务器上的 Ollama {#connecting-to-ollama-on-a-different-server}

```bash
docker run -d -p 3000:8080 -e OLLAMA_BASE_URL=https://example.com -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

### 单用户模式 (无登录) {#single-user-mode-no-login}

```bash
docker run -d -p 3000:8080 -e WEBUI_AUTH=False -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
```

:::warning 警告
在此更改之后，您无法在单用户模式和多账户模式之间进行切换。
:::

---

## 使用 Dev 开发分支 {#using-the-dev-branch}

:::tip 提示
测试 dev 构建版本是极其有价值的贡献方式。您可以在测试实例上运行它，并在 [GitHub](https://github.com/open-webui/open-webui/issues) 上反馈问题。
:::

`:dev` 标签包含了在发布稳定版之前的最新功能。

```bash
docker run -d -p 3000:8080 -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:dev
```

:::warning 警告
**切勿在开发版和生产版之间共享您的数据卷。** 开发版中可能包含不向下兼容的数据库迁移。请务必使用独立的数据卷（例如 `-v open-webui-dev:/app/backend/data`）。
:::

如果您不希望使用 Docker，请参考 [开发 Open WebUI 指南](/getting-started/advanced-topics/development)。

---

## 卸载 {#uninstall}

1. **停止并移除容器：**
    ```bash
    docker rm -f open-webui
    ```

2. **移除镜像 (可选)：**
    ```bash
    docker rmi ghcr.io/open-webui/open-webui:main
    ```

3. **移除数据卷 (可选，这会删除所有数据)：**
    ```bash
    docker volume rm open-webui
    ```
