---
title: "[APT] APT28借高仿UKR.NET网页邮箱登录框与PDF链接窃取政军凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[APT]"
hop: "Hop-62A"
region: "乌克兰/东欧政务与国防"
date: "2025-12"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT28借高仿UKR.NET网页邮箱登录框与PDF链接窃取政军凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者打开伪造账号安全警报的PDF附件并点击内嵌重设密码链接，在高仿UKR.NET网页邮箱登录框中被诱导输入账号密码与二次验证码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：乌克兰/东欧政务与国防 ｜ **时间**：`2025-12`
- **核心摘要**：APT28（BlueDelta）向乌克兰邮箱用户发送附带安全告警PDF的钓鱼邮件，诱导点击内嵌链接跳转至托管于免费云与隧道服务的高仿UKR.NET登录页，直接套取账号密码与两步验证码。

## 2. 端侧用户诱导行为链（四步法）

1. 发送伪造账号异常告警的钓鱼邮件与PDF附件 → 2. 受害者点击PDF内嵌的重设密码链接 → 3. 跳转至高仿UKR.NET网页登录框输入账号密码与MFA码 → 4. 攻击者截获凭据并接管邮箱实施持续情报窃取

## 3. 一手通报与诱骗话术原话

> Insikt Group observed BlueDelta deploy multiple credential-harvesting pages themed as UKR.NET login portals.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器应比对邮箱登录框视觉特征与真实顶级域名，并对跳转自PDF链接的免费托管及隧道域名表单输入实施强拦截。

## 5. 一手核验信源

1. [Recorded Future: BlueDelta's Persistent Campaign Against UKR.NET](https://www.recordedfuture.com/research/bluedeltas-persistent-campaign-against-ukrnet)
2. [Recorded Future: GRU-Linked BlueDelta Evolves Credential Harvesting](https://www.recordedfuture.com/research/gru-linked-bluedelta-evolves-credential-harvesting)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT28_UKRNET_ClonedWebmail_Base64DataIframe_Phish_reportHTML_8d6a24ea|俄 GRU APT28 定向乌克兰 UKR.NET 邮箱钓鱼页 report.html（60KB Base64 data:text/html Iframe 本地克隆登录框实样）]]（`8d6a24eac7a9`，`Web`，永久落盘验证）
