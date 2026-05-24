## 更新 {#updating}

若要将您本地的 Docker 安装更新到最新版本，您可以使用 **Watchtower** 或手动更新容器。

### 选项 1：使用 Watchtower {#option-1-using-watchtower}

通过使用 [Watchtower](https://github.com/nicholas-fedor/watchtower)，您可以使更新过程自动化：

```bash
docker run --rm --volume /var/run/docker.sock:/var/run/docker.sock nickfedor/watchtower --run-once open-webui
```

*(如果您的容器名称不同，请将 `open-webui` 替换为您实际的容器名称。)*

### 选项 2：手动更新 {#option-2-manual-update}

1. 停止并移除当前的容器：

   ```bash
   docker rm -f open-webui
   ```

2. 拉取最新版本的镜像：

   ```bash
   docker pull ghcr.io/open-webui/open-webui:main
   ```

3. 重新启动容器：

   ```bash
   docker run -d -p 3000:8080 -v open-webui:/app/backend/data \
     -e WEBUI_SECRET_KEY="your-secret-key" \
     --name open-webui --restart always \
     ghcr.io/open-webui/open-webui:main
   ```

:::warning 设置 WEBUI_SECRET_KEY
如果没有配置持久化的 `WEBUI_SECRET_KEY`，每次重建容器时，您都将被强制退出登录。可以使用 `openssl rand -hex 32` 命令生成一个秘钥。
:::

有关版本锁定、回滚、自动更新工具和备份流程，请参阅[完整更新指南](/getting-started/updating)。
