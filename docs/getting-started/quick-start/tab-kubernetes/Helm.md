# Kubernetes 中的 Helm 安装配置 {#helm-setup-for-kubernetes}

Helm 可协助您管理 Kubernetes 应用程序。

## 前提条件 {#prerequisites}

- Kubernetes 集群已配置好。
- 已安装 Helm。

## Helm 步骤 {#helm-steps}

1. **添加 Open WebUI Helm 仓库：**

   ```bash
   helm repo add open-webui https://open-webui.github.io/helm-charts
   helm repo update
   ```

2. **安装 Open WebUI Chart：**

   ```bash
   helm install openwebui open-webui/open-webui
   ```

3. **验证安装：**

   ```bash
   kubectl get pods
   ```

:::warning 警告
如果您打算在集群化环境中使用多个节点/Pod/Worker 来扩展 Open WebUI 的规模，您需要配置一个 NoSQL 键值数据库（Redis）。
有一些[环境变量](https://docs.openwebui.com/reference/env-configuration/)必须为所有服务实例设置为相同的值，否则将会发生一致性问题、错误的 Session 会话以及其他问题！

**重要提示：** 默认的向量数据库 (ChromaDB) 使用的是本地 SQLite 支持的客户端，这**对于多副本或多 Worker 部署是不安全的**。SQLite 连接不是 fork 安全的，来自多个进程的并发写入会使 Uvicorn Worker 瞬间崩溃。您**必须**通过 [`VECTOR_DB`](https://docs.openwebui.com/reference/env-configuration#vector_db) 切换到外部向量数据库（PGVector, Milvus, Qdrant），或者通过 [`CHROMA_HTTP_HOST`](https://docs.openwebui.com/reference/env-configuration#chroma_http_host) 将 ChromaDB 作为独立的 HTTP 服务器运行。

有关完整的步骤化扩展演练，请参阅 [扩展 Open WebUI 规模](/getting-started/advanced-topics/scaling)。有关解决多副本问题的排错，请参阅 [扩展与高可用指南](https://docs.openwebui.com/troubleshooting/multi-replica)。
:::

:::danger 升级时的关键注意事项
如果您运行的 Open WebUI 具有多个副本/Pod（`replicaCount > 1`）或 `UVICORN_WORKERS > 1`，您在升级期间**必须**缩减到单个副本/Pod。
1. 将 Deployment 缩容至 1 个副本。
2. 应用升级（拉取新的镜像版本）。
3. 等待 Pod 完全就绪（数据库迁移完成）。
4. 重新扩容至您期望的副本数量。

**不遵守此规定可能会因并发的数据库迁移而导致数据库损坏。**
:::

## 访问 WebUI 界面 {#access-the-webui}

您可以通过端口转发（Port-forwarding）或配置 Ingress 来访问 Open WebUI。

### Ingress 配置 (Nginx) {#ingress-configuration-nginx}
如果您使用的是 **NGINX Ingress Controller**，您可以启用会话亲和性（粘性会话，Sticky sessions）以提高 WebSocket 的稳定性。请将以下 Annotation 批注添加到您的 Ingress 资源中：

```yaml
metadata:
  annotations:
    nginx.ingress.kubernetes.io/affinity: "cookie"
    nginx.ingress.kubernetes.io/session-cookie-name: "open-webui-session"
    nginx.ingress.kubernetes.io/session-cookie-expires: "172800"
    nginx.ingress.kubernetes.io/session-cookie-max-age: "172800"
```

这可确保用户的 Session 会话保持连接到同一个 Pod，从而减少多副本配置中 WebSocket 连接的问题（当然，正确的 Redis 配置可以降低对此的依赖）。

## 卸载 {#uninstall}

1.  **卸载 Helm Release：**
    ```bash
    helm uninstall openwebui
    ```

2.  **移除持久卷声明（警告：这会删除所有数据）：**
    Helm 不会自动删除 PVC，以防止意外的数据丢失。如果您希望清除一切，必须手动删除它们。
    ```bash
    kubectl delete pvc -l app.kubernetes.io/instance=openwebui
    ```
