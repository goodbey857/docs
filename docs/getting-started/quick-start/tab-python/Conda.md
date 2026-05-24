# 使用 Conda 安装 {#install-with-conda}

1. **创建 Conda 环境：**

   ```bash
   conda create -n open-webui python=3.11
   ```

2. **激活环境：**

   ```bash
   conda activate open-webui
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
1. 确保您的 Conda 环境已经**被激活** (`conda activate open-webui`)。
2. 如果激活后依然报错，请尝试直接通过 Python 运行：`python -m open_webui serve`。
3. 如果您希望将数据存储在特定的位置，可以使用：
   - Linux/Mac: `DATA_DIR=./data open-webui serve`
   - Windows (PowerShell): `$env:DATA_DIR=".\data"; open-webui serve`
:::

## 卸载 {#uninstall}

1.  **移除 Conda 环境：**
    ```bash
    conda remove --name open-webui --all
    ```

2.  **清除数据 (警告：这会删除所有数据)：**
    删除您的数据目录（若无特别配置，默认通常为 `~/.open-webui`）：
    ```bash
    rm -rf ~/.open-webui
    ```
