---
sidebar_position: 2
title: "AUTOMATIC1111"
---

:::warning 警告
本教程由社区贡献，不受 Open WebUI 团队支持。它仅作为如何针对您特定使用场景自定义 Open WebUI 的演示。想要贡献？请查看贡献教程。
:::

Open WebUI 支持通过 **AUTOMATIC1111** [API](https://github.com/AUTOMATIC1111/stable-diffusion-webui/wiki/API) 进行图像生成。以下是开始使用的步骤：

### 初始设置 {#initial-setup}

1. 确保您已安装 [AUTOMATIC1111](https://github.com/AUTOMATIC1111/stable-diffusion-webui)。
2. 启动 AUTOMATIC1111 时加上额外的参数以启用 API 访问权限：

```python
/webui.sh --api --listen
```

3. 对于已经预设了环境变量的 WebUI Docker 安装方式，请使用以下命令：

```docker
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -e AUTOMATIC1111_BASE_URL=http://host.docker.internal:7860/ -e ENABLE_IMAGE_GENERATION=True -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

### 配置 Open WebUI 对接 AUTOMATIC1111 {#setting-up-open-webui-with-automatic1111}

1. 在 Open WebUI 中，导航到 **Admin Panel** > **Settings** > **Images**（管理员面板 > 设置 > 图像）菜单。
2. 将 `Image Generation Engine`（图像生成引擎）字段设置为 `Default (Automatic1111)`。
3. 在 API URL 字段中，输入可以访问 AUTOMATIC1111 API 的地址：

![Screenshot of the Open WebUI Images settings page with Default (Automatic1111) selected and the API URL field highlighted.](/images/image-generation-and-editing/automatic1111-settings.png)

```txt
http://<your_automatic1111_address>:7860/
```

如果您在同一台主机上运行 Open WebUI 的 Docker 安装和 AUTOMATIC1111，请使用 `http://host.docker.internal:7860/` 作为您的地址。
