---
title: "[事件] Scattered Spider仿冒Okta登录页结合语音社工劫持MFA"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "北美/欧洲"
date: "2026-01"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] Scattered Spider仿冒Okta登录页结合语音社工劫持MFA

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒企业Okta单点登录门户页面上，配合假冒IT帮助台来电的“强制安全更新”语音指令，被诱导输入企业SSO账密并同步批准MFA推送或提交验证码，导致企业身份被接管。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：北美/欧洲 ｜ **时间**：`2026-01`
- **核心摘要**：攻击者冒充IT帮助台致电员工，以安全更新为由引导访问仿冒Okta登录域，借助实时同步钓鱼套件控制页面流程，诱使输入SSO账密并批准MFA推送或验证码。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者伪造公司内部来电冒充IT帮助台，以强制安全更新或工单处理为由致电目标员工 → 2. 电话引导员工打开高度仿真的企业Okta组合域名钓鱼门户 → 3. 受害者在网页输入企业账密后，攻击者后台实时将凭据填入真实Okta并同步切换受害者浏览器MFA提示界面 → 4. 员工按电话与页面双重指引批准MFA推送或报出验证码，攻击者接管SSO及下游SaaS

## 3. 一手通报与诱骗话术原话

> They can control what pages the target sees in their browser in perfect synchronization with the instructions they are providing on the call.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

对企业SSO全面部署FIDO2/WebAuthn等抗钓鱼硬件密钥或Passkey，并严禁员工通过陌生来电口述的网址登录身份门户。

## 5. 一手核验信源

1. [Phishing kits adapt to the script of callers - Okta Threat Intelligence](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/)
2. [Scattered Spider - CISA Advisory AA23-320A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
