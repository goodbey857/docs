# Podman Kube Play 安装 {#podman-kube-play-setup}

Podman 支持类 Kubernetes 的语法，可用于部署诸如 Pod、挂载卷等资源，而无需承受部署完整 Kubernetes 集群的系统开销。请参见 [Kube Play 官方介绍](https://docs.podman.io/en/latest/markdown/podman-kube-play.1.html)。

如果您尚未安装 Podman，请访问 [Podman 官方网站](https://podman.io/docs/installation)。

## play.yaml 示例 {#example-playyaml}

这里有一个使用 Podman Kube Play 部署的文件示例：

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: open-webui
spec:
  containers:
    - name: container
      image: ghcr.io/open-webui/open-webui:main
      ports:
        - name: http
          containerPort: 8080
          hostPort: 3000
      volumeMounts:
        - mountPath: /app/backend/data
          name: data
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName:  open-webui-pvc
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: open-webui-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```

## 启动 {#starting}

要启动您的 Pod，请运行以下命令：

```bash
podman kube play ./play.yaml
```

## 使用 GPU 支持 {#using-gpu-support}

为了获取 Nvidia GPU 支持，您需要将容器镜像替换为 `ghcr.io/open-webui/open-webui:cuda`，并在 Pod 资源的限制中指定所需的设备（GPU），如下所示：

```yaml
      [...]
      resources:
        limits:
          nvidia.com/gpu=all: 1
      [...]
```

:::important 重要提示
为了让 open-webui 容器成功访问 GPU，您需要在您的 Podman 机器中安装要访问的 GPU 所对应的容器设备接口（Container Device Interface, CDI）。您可以阅读 [Podman GPU 容器访问指南](https://podman-desktop.io/docs/podman/gpu) 了解更多细节。
:::
