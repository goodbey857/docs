## 在 WSL (Windows Subsystem for Linux) 中使用 Docker {#using-docker-with-wsl-windows-subsystem-for-linux}

本指南提供在 Windows Subsystem for Linux (WSL) 环境中配置 Docker 并运行 Open WebUI 的说明。

### 步骤 1：安装 WSL {#step-1-install-wsl}

如果您尚未安装 WSL，请参考 Microsoft 官方文档进行安装：

[安装 WSL](https://learn.microsoft.com/zh-cn/windows/wsl/install)

### 步骤 2：安装 Docker Desktop {#step-2-install-docker-desktop}

在 WSL 环境中，安装 Docker Desktop 是让 Docker 运行最简单的方式。它会自动处理 Windows 和 WSL 之间的集成。

1.  **下载 Docker Desktop：**
    [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)

2.  **安装 Docker Desktop：**
    遵循安装说明，并确保在安装过程中选择 "WSL 2" 作为后端引擎。

### 步骤 3：为 WSL 配置 Docker Desktop {#step-3-configure-docker-desktop-for-wsl}

1.  **打开 Docker Desktop：**
    启动 Docker Desktop 应用程序。

2.  **启用 WSL 集成：**
    - 转到 **Settings > Resources > WSL Integration**（设置 > 资源 > WSL 集成）。
    - 确保勾选 "Enable integration with my default WSL distro"（启用与默认 WSL 发行版的集成）。
    - 如果您使用的是非默认的 WSL 发行版，请从列表中选择它并启用。

### 步骤 4：运行 Open WebUI {#step-4-run-open-webui}

现在，您可以在 WSL 终端中遵循标准 Docker 指令来运行 Open WebUI。

```bash
docker pull ghcr.io/open-webui/open-webui:main
docker run -d -p 3000:8080 -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
```

### 重要注意事项 {#important-notes}

- **在 WSL 中运行 Docker 命令：**
  请始终在您的 WSL 终端中运行 `docker` 命令，而不是在 Windows 的 PowerShell 或命令提示符 (CMD) 中运行。

- **文件系统访问：**
  当使用数据卷挂载 (`-v`) 时，请确保路径可以从您的 WSL 发行版中访问。
