# 使用 Podman {#using-podman}

Podman 是一个用于开发、管理和运行 OCI 容器的无守护进程（Daemonless）容器引擎。

## 基础命令 {#basic-commands}

- **运行容器：**

  ```bash
  podman run -d --name openwebui -p 3000:8080 -v open-webui:/app/backend/data ghcr.io/open-webui/open-webui:main
  ```

- **列出正在运行的容器：**

  ```bash
  podman ps
  ```

## Podman 网络 {#networking-with-podman}

如果遇到网络问题（特别是在 rootless 模式的 Podman 上），您可能需要调整网桥设置。

:::warning Slirp4netns 废弃警告
较旧的 Podman 说明通常推荐使用 `slirp4netns`。然而，`slirp4netns` 目前已**被废弃**，并将在 **Podman 6** 中被彻底移除。

其现代替代方案是 **[pasta](https://passt.top/passt/about/)**，这已是 Podman 5.0+ 中的默认网络驱动。
:::

### 访问宿主机（本地服务） {#accessing-the-host-local-services}

如果您的宿主机上直接运行了 Ollama 或其他服务，请使用特殊的 DNS 名称 **`host.containers.internal`** 来指向您的计算机。

#### 现代方法（Pasta - Podman 5+ 中的默认设置） {#modern-approach-pasta---default-in-podman-5}
通常无需任何特殊参数，即可通过 `host.containers.internal` 访问宿主机。

#### 传统方法（Slirp4netns） {#legacy-approach-slirp4netns}
如果您使用的是较旧版本的 Podman 且 `pasta` 不可用：
1. 确保您已经 [安装了 slirp4netns](https://github.com/rootless-containers/slirp4netns)。
2. 使用以下参数启动容器以允许主机回环（Loopback）：

```bash
podman run -d --network=slirp4netns:allow_host_loopback=true --name openwebui -p 3000:8080 -v open-webui:/app/backend/data ghcr.io/open-webui/open-webui:main
```

### 连接配置 {#connection-configuration}
进入 Open WebUI 后，转到 **设置 > 管理员设置 > 外部连接**，并将您的 Ollama API 连接设置为：
`http://host.containers.internal:11434`

有关高级配置，请参阅 Podman [官方文档](https://podman.io/)。

## 卸载 {#uninstall}

若要卸载以 Podman 运行的 Open WebUI，请遵循以下步骤：

1.  **停止并移除容器：**
    ```bash
    podman rm -f openwebui
    ```

2.  **移除镜像（可选）：**
    ```bash
    podman rmi ghcr.io/open-webui/open-webui:main
    ```

3.  **移除卷（可选，警告：这会删除所有数据）：**
    如果您希望完全删除您的数据（对话、设置等）：
    ```bash
    podman volume rm open-webui
    ```
