# Podman Quadlets (systemd) {#podman-quadlets-systemd}

Podman Quadlets 允许您将容器作为原生的 systemd 服务进行管理。对于使用 systemd 的 Linux 发行版（如 Fedora, RHEL, Ubuntu 等），这是在生产环境中运行容器的推荐方式。

## 🛠️ 安装配置 {#-setup}

1. **创建配置目录：**
   对于非 root 用户的无特权部署（Rootless）：
   ```bash
   mkdir -p ~/.config/containers/systemd/
   ```

2. **创建容器配置文件：**
   创建一个名为 `~/.config/containers/systemd/open-webui.container` 的文件，其内容如下：

   ```ini title="open-webui.container"
   [Unit]
   Description=Open WebUI Container
   After=network-online.target

   [Container]
   Image=ghcr.io/open-webui/open-webui:main
   ContainerName=open-webui
   PublishPort=3000:8080
   Volume=open-webui:/app/backend/data
   
   # 网络：Pasta 是 Podman 5+ 中的默认网络驱动
   # 如果您需要访问宿主机上的服务（如宿主机上的 Ollama）：
   AddHost=host.containers.internal:host-gateway

   [Service]
   Restart=always

   [Install]
   WantedBy=default.target
   ```

3. **重载 systemd 并启动服务：**
   ```bash
   systemctl --user daemon-reload
   systemctl --user start open-webui
   ```

4. **启用开机自启：**
   ```bash
   systemctl --user enable open-webui
   ```

## 📊 状态管理 {#-management}

- **检查状态：**
  ```bash
  systemctl --user status open-webui
  ```

- **查看日志：**
  ```bash
  journalctl --user -u open-webui -f
  ```

- **停止服务：**
  ```bash
  systemctl --user stop open-webui
  ```

:::tip 更新镜像
若要更新镜像，只需拉取新版本（`podman pull ghcr.io/open-webui/open-webui:main`）并重启该服务（`systemctl --user restart open-webui`）。
:::
