### 使用 `uv` 安装 {#installation-with-uv}

`uv` 运行时管理器可确保像 Open WebUI 这样的应用程序能够无缝地进行 Python 环境管理。请遵循以下步骤开始使用：

#### 1. 安装 `uv` {#1-install-uv}

根据您的操作系统选择合适的安装命令：

- **macOS/Linux**：

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

- **Windows**：

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

#### 2. 运行 Open WebUI {#2-run-open-webui}

一旦安装了 `uv`，运行 Open WebUI 就会变得非常简单。使用以下命令，务必设置 `DATA_DIR` 环境变量以避免数据丢失。以下是各个平台的数据路径示例：

- **macOS/Linux**：

  ```bash
  DATA_DIR=~/.open-webui uvx --python 3.11 open-webui@latest serve
  ```

- **Windows** (PowerShell)：

  ```powershell
  $env:DATA_DIR="C:\open-webui\data"; uvx --python 3.11 open-webui@latest serve
  ```

:::tip 为什么要设置 DATA_DIR？
设置 `DATA_DIR` 可以确保您的对话和设置被保存在可预期的位置。如果不设置它，`uvx` 可能会将其存储在临时文件夹中，而该文件夹在进程结束时会被自动删除。
:::

## 卸载 {#uninstall}

若要移除以 `uvx` 运行的 Open WebUI：

1.  **停止服务器：**
    在运行服务器的终端中按下 `Ctrl+C`。

2.  **从 UV 中卸载：**
    输入 `uv tool uninstall open-webui`

3.  **可用的清理命令：**
    `uvx` 命令会以临时或从缓存中运行的方式执行应用程序。若要移除缓存的组件：
    ```bash
    uv cache clean
    ```

4.  **清除数据 (警告：这会删除所有数据)：**
    删除您的数据目录（默认为 `~/.open-webui` 或您在 `DATA_DIR` 中设置的路径）：
    ```bash
    rm -rf ~/.open-webui
    ```
