## 前置条件 {#prerequisites}

- 正在运行的 Kubernetes 集群 (v1.24+)
- 已安装 [Helm](https://helm.sh/docs/intro/install/) v3
- 已配置访问集群的 `kubectl`
- [Open WebUI 内部企业版许可证](https://openwebui.com/enterprise)（生产环境部署必需）

## 使用 Helm 部署 {#deploy-with-helm}

Open WebUI Helm chart 将 Terminals 作为一个可选的子 chart（subchart）包含在内。在您的 values 文件中添加 `terminals` 部分：

```yaml
# values.yaml
terminals:
  enabled: true
  apiKey: ""  # 如果留空则自动生成

  crd:
    install: true

  operator:
    image:
      repository: ghcr.io/open-webui/terminals-operator
      tag: latest

  orchestrator:
    image:
      repository: ghcr.io/open-webui/terminals
      tag: latest
    backend: kubernetes-operator
    terminalImage: "ghcr.io/open-webui/open-terminal:latest"
    idleTimeoutMinutes: 30
```

随后执行安装或升级：

```bash
helm upgrade --install open-webui open-webui/open-webui \
  -f values.yaml \
  --namespace open-webui --create-namespace
```

:::tip 自动配置连接
当 `terminals.enabled` 为 `true` 时，Helm chart 会自动设置 `TERMINAL_SERVER_CONNECTIONS` 以指向集群内部的编排器（orchestrator）。无需进行任何手动连接配置。
:::

### 验证 {#verify}

```bash
# 检查所有 Pod 是否均在运行
kubectl get pods -n open-webui -l app.kubernetes.io/part-of=open-terminal

# 检查 CRD 是否已成功安装
kubectl get crd terminals.openwebui.com
```

---

## 部署的内容 {#what-gets-deployed}

当 `terminals.enabled: true` 时，Helm chart 会创建以下资源：

| 资源 | 用途 |
| :--- | :--- |
| **CRD** (`terminals.openwebui.com`) | 定义 `Terminal` 自定义资源 |
| **Operator 部署** | Kopf 控制器，负责监听 Terminal CR 资源并自动配置 Pod、Service、PVC、Secret |
| **Orchestrator 部署 + Service** | FastAPI 服务，接收来自 Open WebUI 的请求并代理到对应的用户 Pod |
| **Secret** | 共享 API 密钥（如果不提供则会自动生成） |

对于**每个用户的终端**，Operator 会创建一个 Pod、Service、Secret（API 密钥），以及可选的持久化存储 PVC。

---

## 生命周期 {#lifecycle}

当用户激活终端时，编排器会创建一个 `Terminal` CR。随后 Operator 会配置一个带有 Service、Secret 和可选 PVC 的 Pod。一旦 Pod 通过了就绪检查（readiness check），编排器就会将流量代理到其中。

当终端的空闲时间超过 `idleTimeoutMinutes` 时，Operator 会删除该 Pod，但保留其 PVC 和 Secret。在下一次发起请求时，系统会重新创建一个附带了原有 PVC 的全新 Pod，以此**确保用户数据在空闲释放周期之间得以持久保留**。

```bash
# 列出所有终端
kubectl get terminals -n open-webui

# 查看特定终端的详细信息
kubectl describe terminal <name> -n open-webui

# 删除终端（子资源将会被自动执行垃圾回收并删除）
kubectl delete terminal <name> -n open-webui
```

---

## 监控 {#monitoring}

```bash
# Operator 日志
kubectl logs -n open-webui deployment/<release>-terminals-operator --tail=50

# Orchestrator 日志
kubectl logs -n open-webui deployment/<release>-terminals-orchestrator --tail=50
```

---

<details>
<summary>Terminal CRD 参考说明</summary>

### Spec 字段

| 字段 | 类型 | 默认值 | 描述 |
| :--- | :--- | :--- | :--- |
| `userId` | string | *（必填）* | Open WebUI 用户 ID |
| `image` | string | `ghcr.io/open-webui/open-terminal:latest` | 容器镜像 |
| `resources.requests.cpu` | string | `100m` | CPU 请求值 |
| `resources.requests.memory` | string | `256Mi` | 内存请求值 |
| `resources.limits.cpu` | string | `1` | CPU 限制值 |
| `resources.limits.memory` | string | `1Gi` | 内存限制值 |
| `idleTimeoutMinutes` | integer | `30` | 停止 Pod 前的空闲超时时间 |
| `packages` | array | `[]` | 预先安装的 apt 软件包 |
| `pipPackages` | array | `[]` | 预先安装的 pip 软件包 |
| `persistence.enabled` | boolean | `true` | 是否启用持久化存储 |
| `persistence.size` | string | `1Gi` | PVC 大小 |
| `persistence.storageClass` | string | *（集群默认）* | 存储类（Storage class） |

### Status 字段

| 字段 | 描述 |
| :--- | :--- |
| `phase` | 状态阶段：`Pending`（挂起）、`Provisioning`（配置中）、`Running`（运行中）、`Idle`（空闲）或 `Error`（错误） |
| `podName` | 终端 Pod 的名称 |
| `serviceUrl` | 集群内终端的 Service URL |
| `apiKeySecret` | 保存终端 API 密钥的 Secret 名称 |
| `lastActivityAt` | 上一次被代理请求的时间戳 |

</details>

<details>
<summary>完整 Helm values 参考</summary>

| 键 | 默认值 | 描述 |
| :--- | :--- | :--- |
| `terminals.enabled` | `false` | 启用 Terminals 子 chart |
| `terminals.apiKey` | (空) | 共享 API 密钥（如果留空则自动生成） |
| `terminals.existingSecret` | (空) | 预先存在的 Secret 名称（键为：`api-key`） |
| `terminals.crd.install` | `true` | 安装 Terminal CRD |
| `terminals.operator.image.repository` | `ghcr.io/open-webui/terminals-operator` | Operator 镜像 |
| `terminals.operator.image.tag` | `latest` | Operator 镜像标签 |
| `terminals.operator.replicaCount` | `1` | Operator 副本数 |
| `terminals.orchestrator.image.repository` | `ghcr.io/open-webui/terminals` | Orchestrator 镜像 |
| `terminals.orchestrator.image.tag` | `latest` | Orchestrator 镜像标签 |
| `terminals.orchestrator.backend` | `kubernetes-operator` | 后端类型 |
| `terminals.orchestrator.terminalImage` | `ghcr.io/open-webui/open-terminal:latest` | 用户 Pod 的默认镜像 |
| `terminals.orchestrator.idleTimeoutMinutes` | `30` | 空闲超时时间（分钟） |
| `terminals.orchestrator.service.type` | `ClusterIP` | Orchestrator Service 类型 |
| `terminals.orchestrator.service.port` | `8080` | Orchestrator Service 端口 |

</details>

<details>
<summary>RBAC 权限要求（仅手动安装时必需）</summary>

如果不使用 Helm chart，Operator 的 ServiceAccount 需要具有包含以下权限的 ClusterRole：

| 资源 | 动作 (Verbs) |
| :--- | :--- |
| `terminals.openwebui.com` | get, list, watch, create, update, patch, delete |
| `pods`, `services`, `persistentvolumeclaims`, `secrets` | get, list, watch, create, update, patch, delete |
| `events` | create |
| `configmaps`, `leases` | get, list, watch, create, update, patch |

</details>
