# 使用虚拟环境 {#using-virtual-environments}

使用 `venv` 创建隔离的 Python 环境。

## Venv 步骤 {#venv-steps}

1. **创建虚拟环境：**

   ```bash
   python3 -m venv venv
   ```

2. **激活虚拟环境：**

   - 在 Linux/macOS 上：

     ```bash
     source venv/bin/activate
     ```

   - 在 Windows 上：

     ```bash
     venv\Scripts\activate
     ```

3. **安装 Open WebUI：**

   ```bash
   pip install open-webui
   ```

4. **启动服务器：**

   ```bash
   open-webui serve
   ```

:::tip 提示：“open-webui: command not found” 报错？
如果您的终端提示该命令不存在：
1. 确保您的虚拟环境已经**被激活**（参见步骤 2）。
2. 如果激活后依然报错，请尝试直接通过 Python 运行：`python -m open_webui serve`。
3. 如果您希望将数据存储在特定的位置，请使用：`DATA_DIR=./data open-webui serve`。
:::

## 卸载 {#uninstall}

1.  **删除虚拟环境：**
    直接删除 `venv` 文件夹：
    ```bash
    rm -rf venv
    ```

2.  **清除数据 (警告：这会删除所有数据)：**
    删除您的数据目录（若无特别配置，默认通常为 `~/.open-webui`）：
    ```bash
    rm -rf ~/.open-webui
    ```
