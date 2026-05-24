---
sidebar_position: 0
title: "Multi-User Setup"
---

# 为团队设置 Open Terminal {#setting-up-open-terminal-for-a-team}

当您的团队中有多人需要通过 Open WebUI 访问终端时，您有两种选择。

| | 单个容器 | 每用户独立容器 |
| :--- | :--- | :--- |
| **方式** | 一个容器，内部划分独立账户 | 每个用户获得自己专属的容器 |
| **隔离性** | 文件是独立的，但它们共享同一个系统 | 完全隔离 —— 所有内容都是独立的 |
| **设置** | 仅需一个额外设置 | 额外的编排服务 |
| **最适合** | 您所信任的小型团队 | 生产环境、较大型团队、非受信任用户 |
| **包含于** | Open Terminal（免费） | [Terminals](https://github.com/open-webui/terminals)（企业版） |

:::danger 多用户 Open WebUI 部署必备
如果您的 Open WebUI 实例有**多个用户账户**，并且跨用户共享同一个终端服务器连接，您**必须**使用以下两种隔离模式之一。如果不启用 `OPEN_TERMINAL_MULTI_USER=true`（或不通过 Terminals 启用每用户独立容器）使用单个 Open Terminal 容器，所有用户都将处于相同的 shell、相同的文件系统和相同的网络命名空间中 —— 这意味着任何用户都可以读取、修改或替换任何其他用户的文件，以共享用户的身份运行命令，并绑定共享端口。这在多用户 Open WebUI 中是不被支持的安全隐患配置。

对于具有**非受信任用户**的部署（开放注册、面向公众的门户、混合租户设置），方案 1 本身也是不够的 —— 文件隔离并不能延伸到网络命名空间，因此用户仍然可以通过共享容器上的绑定端口来相互访问。对于这些部署，请使用**方案 2（通过 Terminals 启用每用户容器）**，或者在方案 1 的基础上叠加 `TERMINAL_PROXY_HEADERS` 以限制在用户浏览器中代理响应的功能。
:::

---

## 方案 1：内置多用户模式 {#option-1-built-in-multi-user-mode}

最简单的方法。只需添加一个设置，每个人就会自动获得一个独立的工作区。

```bash
docker run -d --name open-terminal -p 8000:8000 \
  -v open-terminal:/home \
  -e OPEN_TERMINAL_MULTI_USER=true \
  -e OPEN_TERMINAL_API_KEY=your-secret-key \
  ghcr.io/open-webui/open-terminal
```

{/* TODO: Screenshot — Docker run command in terminal with the MULTI_USER=true flag highlighted. */}

### 会发生什么 {#what-happens}

当有人通过 Open WebUI 使用终端时，Open Terminal 会自动：

1. 为该用户创建一个个人账户（基于他们的 Open WebUI 用户 ID）
2. 在 `/home/{user-id}` 设置一个私有主文件夹
3. 在他们自己的账户下运行他们的所有命令
4. 将他们的文件访问限制在他们自己的文件夹内

每个用户在文件浏览器中只能看到自己的文件。

{/* TODO: Screenshot — Two views side by side: User A's file browser showing /home/user-a/ with their files, and User B's file browser showing /home/user-b/ with completely different files. */}

### 共享 vs. 独立 {#whats-shared-vs-separate}

| | 每个用户独立 | 共享 |
| :--- | :--- | :--- |
| 主文件夹和文件 | ✔ | |
| 运行命令 | ✔ | |
| 系统软件包 | | ✔ |
| CPU 和内存 | | ✔ |
| 网络访问 | | ✔ |

:::warning 适合小团队，不适合生产环境
这种模式给每个人都分配了自己专属的工作区，但他们都在同一个容器内运行。资源压力（内存、CPU）是共享的，**网络命名空间也是共享的** —— 绑定了某个端口（例如 `python -m http.server 8080`）的用户可以通过该端口上的任何其他用户的终端服务器代理 URL 被访问。在此模式下，每用户的文件隔离**无法**延伸为每用户的网络隔离。

请将此模式用于受信任的小型团队 —— 不要用于广泛开放的部署。对于非受信任的多用户部署，请使用下面的**方案 2（每用户独立容器）**，或者叠加 [`TERMINAL_PROXY_HEADERS`](/reference/env-configuration#terminal_proxy_headers) 配置以将代理响应锁定到沙箱 CSP 中。
:::

```mermaid
flowchart LR
    OW["Open WebUI"]

    subgraph container ["单个 Open Terminal 容器"]
        direction TB
        UA["/home/user-a"]
        UB["/home/user-b"]
        UC["/home/user-c"]
        SH["共享：CPU、内存、<br/>软件包、网络"]
    end

    OW --> container

    style OW fill:#4a90d9,color:#fff
    style UA fill:#27ae60,color:#fff
    style UB fill:#27ae60,color:#fff
    style UC fill:#27ae60,color:#fff
    style SH fill:#e67e22,color:#fff
    style container fill:#f0f0f0,stroke:#ccc
```

---

## 方案 2：使用 Terminals 的每用户独立容器 {#option-2-per-user-containers-with-terminals}

对于较大规模的部署或当您需要真正的隔离时，[**Terminals**](../terminals/) 为每个用户提供自己的容器，与其他人完全隔离。

- **完全隔离** — 每个用户的容器都是独立的，拥有自己的文件、进程和资源
- **按需生成** — 容器在用户启动会话时创建，并在空闲时进行清理
- **资源控制** — 为每个用户或每个环境设置 CPU、内存和存储限制
- **多种环境** — 为不同团队提供不同的设置（例如数据科学、软件开发）
- **Kubernetes 支持** — 支持 Docker、Kubernetes 和 k3s

```mermaid
flowchart LR
    OW["Open WebUI"]
    OR["编排器"]
    OW --> OR
    OR --> CA["容器<br/>用户 A"]
    OR --> CB["容器<br/>用户 B"]
    OR --> CC["容器<br/>用户 C"]

    style OW fill:#4a90d9,color:#fff
    style OR fill:#e67e22,color:#fff
    style CA fill:#27ae60,color:#fff
    style CB fill:#27ae60,color:#fff
    style CC fill:#27ae60,color:#fff
```

提供两种部署后端：

- **[Docker 后端](../terminals/)** — 在单个 Docker 主机上运行。最适合中小型团队或没有 Kubernetes 的环境。
- **[Kubernetes Operator](../terminals/)** — 使用基于 CRD 的 Operator 的生产级部署。通过 Helm chart 与 Open WebUI 一同部署。

:::info 需要企业版许可证
Terminals 需要 [Open WebUI 企业版许可证](https://openwebui.com/enterprise)。有关许可证详情，请参阅 [Terminals 仓库](https://github.com/open-webui/terminals)。
:::

## 相关内容 {#related}

- [Terminals 概述 →](../terminals/)
- [Terminals: Docker 后端 →](../terminals/)
- [Terminals: Kubernetes Operator →](../terminals/)
- [安全最佳实践 →](./security)
- [所有配置选项 →](./configuration)
