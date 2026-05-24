---
sidebar_position: 1
title: "架构与高可用"
---

### 专为关键任务的可靠性而构建 {#built-for-mission-critical-reliability}

当 AI 成为您组织运营的核心时，停机时间不仅会带来不便，而且代价高昂。Open WebUI 的底层架构旨在支持企业级部署，在这些部署中，可靠性是必选项。

无论您是支持一个 15 人的试点团队，还是一个拥有数千名用户的全球团队，Open WebUI 的架构都会随着您的需求增长而进行相应的扩展，而无需完全重构。

### 架构概述 {#architecture-overview}

#### 无状态、容器优先的设计 {#stateless-container-first-design}

Open WebUI 遵循**无状态、容器优先的架构**，这意味着您不受单个服务器的限制。这种设计理念实现了：

* **水平扩展**：随着需求的增长，添加更多实例，而不是升级到更大（且更昂贵）的硬件。
* **灵活部署**：在本地（On-premise）、私有云或混合环境中运行，无需更改架构。
* **容器编排兼容性**：完全支持 Kubernetes、Docker Swarm 和其他编排平台。

对于决策者来说，这意味着您在 Open WebUI 中的初始投资不会变成技术债务。支持您概念验证（PoC）的相同架构可以直接进行扩展，以支持您的整个组织。

### 高可用配置 {#high-availability-configuration}

对于对正常运行时间有严格要求的组织，Open WebUI 支持生产级高可用配置：

| 组件 | 能力 |
| :--- | :--- |
| **负载均衡 (Load Balancing)** | 在负载均衡器后面部署多个容器实例，以实现高弹性和最佳性能。 |
| **外部数据库 (External Databases)** | 主数据库使用 PostgreSQL（多实例部署不支持 SQLite）。 |
| **外部向量数据库 (External Vector Database)** | 使用客户端-服务器模式的向量数据库（PGVector, Milvus, Qdrant）或 HTTP 服务器模式下的 ChromaDB。默认的 ChromaDB 本地模式使用 SQLite，这对于多进程访问是不安全的。 |
| **Redis** | 实例之间的会话管理、WebSocket 协同和配置同步所必需的。 |
| **持久化存储 (Persistent Storage)** | 灵活的存储后端，以满足您的数据驻留和性能要求。 |
| **可观测性 (Observability)** | 与现代日志记录和指标工具集成，进行主动监控。 |

通过合理的配置，Open WebUI 旨在支持适合企业环境的高可用性。

### 实践中的可扩展性 {#scalability-in-practice}

Open WebUI 的可扩展性不仅体现在理论上，更是**在实践部署中得到了印证**。该平台在支持极高用户数量的部署中已经备受信任，包括：

* 🎓 **大学** 管理着全校范围内的 AI 访问。
* 🏢 **跨国企业** 跨地区和业务部门进行部署。
* 🏛️ **大型组织** 在高负载下需要始终如一的稳定性能。

配合正确的基础设施配置，Open WebUI 可以从试点项目无缝扩展到全球范围内支撑关键任务的大型部署。

### 这对您的组织意味着什么 {#what-this-means-for-your-organization}

#### 针对 IT 领导层 {#for-it-leadership}

您采用的不是一个随着业务增长就需要被替换掉的工具。Open WebUI 的架构支持您的长期 AI 战略，而无需强制进行数据迁移或重构平台。

#### 针对安全与合规团队 {#for-security-compliance-teams}

无状态架构和灵活的部署选项意味着您可以轻松满足数据驻留要求，并保持对 AI 基础设施驻留位置的控制。

#### 针对财务与采购 {#for-finance-procurement}

水平扩展意味着您只需按需支付容量费用。无需“以防万一”而超额配置昂贵的硬件。

--- 

[**联系企业销售 → sales@openwebui.com**](mailto:sales@openwebui.com)
