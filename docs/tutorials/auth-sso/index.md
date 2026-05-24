---
sidebar_position: 0
title: "身份认证与 SSO"
---

# 🔐 身份认证与 SSO 教程

**将 Open WebUI 连接到您的身份提供商，以实现单点登录、LDAP 和群组同步。**

这些社区贡献的指南逐步介绍了实际的身份验证设置。有关官方 SSO 配置参考，请参阅 [SSO (OAuth, OIDC, Trusted Header)](/features/authentication-access/auth/sso)。

---

| 教程 | 您将实现的目标 | 受众 |
|----------|-------------------|----------|
| [Okta SSO (OIDC)](./okta-oidc-sso) | 使用 Okta 实现单点登录，可选群组同步和 MFA | 👤 管理员 · ⏱️ 30 分钟 |
| [Azure AD LDAP](./azure-ad-ds-ldap) | 针对 Azure AD Domain Services 的安全 LDAP 身份验证 | 👤 管理员 · ⏱️ 45 分钟 |
| [双 OAuth 设置](./dual-oauth-configuration) | 同时运行 Microsoft 和 Google OAuth | 👤 管理员 · ⏱️ 15 分钟 |
| [Entra ID 群组名称同步](./entra-group-name-sync) | 来自 Microsoft Entra 的人类可读群组名称，而非 GUID | 👤 管理员 · ⏱️ 30 分钟 |
| [Tailscale](./tailscale) | 通过 Tailscale Serve 实现 HTTPS 和 SSO，以及使用 Funnel 构建安全隧道 | 👤 管理员 · ⏱️ 20 分钟 |
