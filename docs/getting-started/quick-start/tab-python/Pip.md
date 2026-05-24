### 使用 pip 安装 {#installation-with-pip}

这是使用 Python 安装 Open WebUI 最简单的方式。

#### 1. 安装 Open WebUI {#1-install-open-webui}

```bash
pip install open-webui
```

#### 2. 启动服务器 {#2-start-the-server}

```bash
open-webui serve
```

Open WebUI 现在在 [http://localhost:8080](http://localhost:8080) 运行。

:::tip 提示：“open-webui: command not found” 报错？
1. 如果您使用了虚拟环境，请确保它已被激活。
2. 尝试直接运行：`python -m open_webui serve`
3. 将数据存储在特定的位置：`DATA_DIR=./data open-webui serve`
:::

## 卸载 {#uninstall}

1. **卸载软件包：**
    ```bash
    pip uninstall open-webui
    ```

2. **清除数据 (可选，这会删除所有数据)：**
    ```bash
    rm -rf ~/.open-webui
    ```
