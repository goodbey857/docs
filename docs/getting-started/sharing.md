---
sidebar_position: 15
title: "分享 Open WebUI"
---

# 分享 Open WebUI (Sharing)

**只需一次部署，即可为您的整个团队提供 AI 算力服务。**

Open WebUI 天生为了分享和团队协同而设计。仅需在服务器上部署一个单一的实例，就能为您的整个组织提供流畅的服务。团队成员只需要打开浏览器，即可直接开启 AI 对话。无需在每个人桌面上层层安装客户端，不存在客户端依赖，也更不会将敏感数据零碎零散地遗留在不同的物理设备上。

---

## 专为团队设计

### 极度简化的员工入伙体验
终端用户完全不需要在本地安装任何软件，不需要配置 Docker，更不需要触碰终端命令行。他们只需打开浏览器，直接导航到您实例的局域网/公网 URL，登录即可开始对话。

### 协同智能 (Collaborative Intelligence)
共享的实例意味着知识的汇聚与共享。

| 协同功能 | 核心价值说明 |
| :--- | :--- |
| **[频道 (Channels)](/features/channels)** | 专属于您团队和 AI 模型实时协同的持久工作空间 |
| **共享聊天** | 将您与 AI 精彩对话的精准历史快照，一键生成链接发送给同事 |
| **全局提示词与知识库** | 在 Workspace 中构建好针对特定业务的专用 Agents，瞬间发布给全团队成员使用 |

### 算力资源汇聚共享 (Shared Compute)
在运行本地开源模型时，无需在每台办公桌上都配置高成本的显卡硬件，只需一台性能强劲的集中式 GPU 服务器（或算力集群），即可服务整个企业团队。

### 集中式管理员管控
从一个地方掌控全局：自由控制用户可以访问哪些模型、深度配置 [**基于角色的权限访问控制 (RBAC)**](/features/authentication-access/rbac)、实时调阅全局操作审计日志，并在需要时全局关闭特定功能。

---

## 将您的实例向团队公开

若要分享您的 Open WebUI，您需要让它能够在网络中被其他设备访问。以下是三种最常用的部署与共享方法，从简单的局域网访问到生产级的企业级公网域名部署全线支持。

### 1. 零配置局域网分享 (Zero-Config LAN)
如果您的团队成员身处同一个物理局域网（LAN）或同一个安全 VPN 虚拟网中，他们只需直接通过您主机的局域网 IP 地址及映射端口即可直接访问 Open WebUI。

> 示例：`http://192.168.1.100:3000`

### 2. 安全私有网隔离分享 (推荐)
适用于远程协同团队，且不需要将 AI 服务向完全公开的互联网暴露的场景。这能通过加密隧道提供极致安全的远程访问，无需在路由器上开启任何危险的公网端口映射。

| 推荐隧道工具 | 核心优势说明 |
| :--- | :--- |
| **[Tailscale](/reference/https/tailscale)** | 基于 WireGuard 构建的极速虚拟私有网，带 MagicDNS 服务（如 `https://open-webui.tailnet-name.ts.net`） |
| **[Cloudflare Tunnels](/reference/https/cloudflare-tunnel)** | 借助 Cloudflare 全球边缘网络，结合 Cloudflare Access (Zero Trust) 零信任实现高水准企业访问控制 |
| **[ngrok](/reference/https/ngrok)** | 极其便捷的临时公网分享，最适合开发调试、汇报演示或临时测试 |

### 3. 公网 HTTPS 部署 (Nginx 等反向代理)
对于正式的商业与生产环境部署，建议将 Open WebUI 放置在反向代理（Reverse Proxy）的后方，在您自有的企业公网域名（如 `ai.yourcompany.com`）上进行 SSL/TLS 证书卸载与 HTTPS 加密。

| 推荐反向代理服务器 | 核心优势说明 |
| :--- | :--- |
| **[Nginx](/reference/https/nginx)** | 行业公认的标准 Web 服务器与高性能反向代理 |
| **[Caddy](/reference/https/caddy)** | 极其轻量，支持极简配置以及开箱即用的自动化证书续签管理 |
| **[HAProxy](/reference/https/haproxy)** | 具备极强并发处理性能的四层/七层负载均衡与代理服务器 |

---

## 团队成员接入与入伙流程

一旦您的实例已经能在网络中被访问，您需要合理规划并管理团队成员注册与登录的权限。

### 管理员审批 Pending 队列
第一位在系统中完成注册登记的用户将自动晋升为 **系统管理员 (Administrator)**。在此之后注册的所有新用户，其状态默认会被归入 **Pending (待审批)** 队列中，他们将被严格阻断在登录界面，无法访问任何模型或功能，直到系统管理员手动审批通过其账号。

### 企业级单点登录 (SSO)
对于规模庞大、手动审批无法承载的企业和组织，Open WebUI 能无缝对接您已有的身份认证源。

| 认证体系 | 核心支持能力 |
| :--- | :--- |
| **OAuth / OIDC 认证** | 支持直接通过 **Google**、**Microsoft**、**Okta** 或 **Keycloak** 统一登录鉴权 |
| **用户组自动映射** | 将您的身份服务商（IdP）中的部门用户组，直接自动映射为 Open WebUI 对应的团队群组 |
| **[SCIM 2.0](/features/authentication-access/auth/scim)** | 自动在多节点中同步、配置与解绑企业账号与部门群组资产 |

[**详细了解如何配置企业级单点登录 (SSO) →**](/features/authentication-access/auth/sso)
