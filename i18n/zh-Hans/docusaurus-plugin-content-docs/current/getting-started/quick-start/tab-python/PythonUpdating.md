# 使用 Python 更新 {#updating-with-python}

若要使用 `pip` 将您本地安装的 **Open WebUI** 软件包更新到最新版本，请遵循以下简单步骤：

```bash
pip install -U open-webui
```

`-U`（或 `--upgrade`）参数可确保 `pip` 将该软件包升级到最新的可用版本。

升级后，请重新启动服务器并验证其是否正确启动：

```bash
open-webui serve
```

:::warning 多 Worker 环境警告
如果您运行的 Open WebUI 设置了 `UVICORN_WORKERS > 1`（例如，在生产环境中），您**必须**确保更新的数据迁移首先在单个 Worker 上运行，以防止数据库 Schema 损坏。

**正确的更新步骤：**
1. 使用 `pip` 更新 `open-webui`。
2. 启动应用程序时，设置环境变量 `UVICORN_WORKERS=1`。
3. 等待应用程序完全启动并完成所有数据迁移。
4. 停止并重新启动应用程序，还原为您期望的 Worker 数量。
:::

有关版本锁定、回滚和备份流程，请参阅[完整更新指南](/getting-started/updating)。
