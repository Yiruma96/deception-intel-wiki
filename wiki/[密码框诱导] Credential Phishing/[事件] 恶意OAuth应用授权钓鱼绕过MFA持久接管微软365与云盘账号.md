---
title: "[事件] 恶意OAuth应用授权钓鱼绕过MFA持久接管微软365与云盘账号"
schema_version: "2.2"
hop: "Hop-36A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球企业"
date: "2026-09"
tactics: ["Credential Access", "Persistence"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] 恶意OAuth应用授权钓鱼绕过MFA持久接管微软365与云盘账号

## 1. 事件摘要与核心载体
Proofpoint 与 FBI IC3（2026 年 5 月与 9 月连续预警）披露，攻击者批量注册仿冒企业协作应用的恶意 OAuth 应用（含 Kali365 PhaaS 套件），通过合法云厂商授权页或设备代码登录流诱导员工点击“允许”，直接窃取访问与刷新令牌，绕过密码与 MFA 且在重置密码后仍维持持久访问。

## 2. 端侧交互行为链（4 阶段）
1. 经私信或伪装云协作/会议邀请的邮件投递真实云厂商 OAuth 授权链接或设备代码 → 2. 受害者在官方域名页面完成登录并误点“允许”授予读写权限 → 3. 攻击者后台直接获取 OAuth 令牌，完全绕过密码与 MFA 防护 → 4. 持续静默读取邮件、网盘与聊天记录并伺机发起内部横向钓鱼。

## 3. 权威披露原话与诱骗信号
> By registering malicious applications through legitimate authorization protocols and using social engineering tactics, cyber actors can bypass both passwords and multi-factor authentication, which makes consent phishing especially dangerous.

## 4. 3B Agent 端侧防御与检测要点
企业云租户应默认禁止普通用户自助审批第三方 OAuth 应用权限并限制设备代码流；端侧 Agent 对非官方发布者请求邮件/网盘全量读写权限的授权弹窗触发高危告警。

## 5. 权威一手信源
- [FBI IC3 PSA260901: Malicious Cyber Actors Gain Access Through Consent Phishing](https://www.ic3.gov/PSA/2026/PSA260901)
- [Proofpoint: Microsoft OAuth App Impersonation Campaign](https://www.proofpoint.com/us/blog/threat-insight/microsoft-oauth-app-impersonation-campaign-leads-mfa-phishing)
