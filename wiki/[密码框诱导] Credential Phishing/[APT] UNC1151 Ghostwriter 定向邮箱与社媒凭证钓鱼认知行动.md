---
title: "[APT] UNC1151 Ghostwriter 定向邮箱与社媒凭证钓鱼认知行动"
schema_version: "2.2"
hop: "Hop-32B"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "东欧/欧洲"
date: "2024-03"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] UNC1151 Ghostwriter 定向邮箱与社媒凭证钓鱼认知行动

## 1. 事件摘要与核心载体
UNC1151（Ghostwriter）广泛利用第三方邮件投递服务与开源钓鱼框架针对东欧政务、军警与媒体人员开展定向网页邮箱与社交账号钓鱼，得手后劫持权威账号发布伪造信息实施影响力认知行动。

## 2. 端侧交互行为链（4 阶段）
1. 借合法邮件中继与仿冒域名向目标批量投递账号异常或安全核验钓鱼邮件 → 2. 诱导受害者在仿冒本地网页邮箱或社交登录页输入账号密码 → 3. 接管受害者真实账号并篡改登录控制权限 → 4. 以权威人士身份发布伪造声明或二次扩散恶意链接。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字钓鱼文案（以账号安全告警与政务/媒体协同通知为主）。

## 4. 3B Agent 端侧防御与检测要点
强制核验邮箱与社媒真实域名并启用抗钓鱼 MFA；端侧密码管理器自动校验域绑定，拒绝在非官方域名填充凭证。

## 5. 权威一手信源
- [Mandiant: Ghostwriter Update Report (PDF)](https://services.google.com/fh/files/misc/ghostwriter_update_report.pdf)
