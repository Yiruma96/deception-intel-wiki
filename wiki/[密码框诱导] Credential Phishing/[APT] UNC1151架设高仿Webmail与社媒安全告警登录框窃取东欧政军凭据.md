---
title: "[APT] UNC1151架设高仿Webmail与社媒安全告警登录框窃取东欧政军凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[APT]"
hop: "Hop-66B"
region: "波兰 / 乌克兰 / 波罗的海 / 德国"
date: "2021-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] UNC1151架设高仿Webmail与社媒安全告警登录框窃取东欧政军凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在浏览器跳转的高仿邮箱或社媒登录界面中，被“账号存在可疑登录活动需立即验证”的安全告警邮件诱导，在伪造密码框内输入真实账号与登录凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：波兰 / 乌克兰 / 波罗的海 / 德国 ｜ **时间**：`2021-03`
- **核心摘要**：UNC1151（Ghostwriter）针对东欧与北约政军官员及媒体人发送“账号异常活动”告警邮件，诱导点击链接进入高仿Webmail、Gmail与社媒登录门户输入密码，盗号后接管账号散布虚假信息战内容。

## 2. 端侧用户诱导行为链（四步法）

1. 向东欧政军官员与媒体人发送仿冒邮箱或平台官方的安全告警钓鱼邮件 → 2. 受害者点击验证链接经跳转进入高仿Webmail或社媒登录页面 → 3. 在伪造账号密码输入框中提交真实邮箱与社媒凭据 → 4. 攻击者接管账号窃取通信机密并冒名发布伪造政治声明

## 3. 一手通报与诱骗话术原话

> Suspicious activity was detected on your account; please sign in immediately to verify your identity.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

对政务与个人核心邮箱强制启用基于FIDO2/WebAuthn的防钓鱼硬件多因素认证，并在密码框输入前核验域名证书。

## 5. 一手核验信源

1. [Mandiant: Cyber Espionage Group UNC1151 Likely Conducts Ghostwriter Influence Activity](https://services.google.com/fh/files/misc/ghostwriter_update_report.pdf)
2. [Censys: UNC1151 Phishing Email Targeting Belarusian Politician Points to Multi-National Campaign](https://censys.com/blog/unc1151-phishing-email-campaign/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_HTML_Zimbra_INE_Portugal_SmartForms_SaaS_Exfil_202502_f138eca5|Web 2025-02 葡萄牙国家统计局 Zimbra 邮箱高仿钓鱼页（直链官网 CSS + 滥用 smartforms[.]dev 无服务表单外传实样）]]（`f138eca5b997`，`Web`，永久落盘验证）
