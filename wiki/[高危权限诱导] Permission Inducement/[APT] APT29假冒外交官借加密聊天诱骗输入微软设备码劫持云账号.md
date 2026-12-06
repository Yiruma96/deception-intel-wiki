---
title: "[APT] APT29假冒外交官借加密聊天诱骗输入微软设备码劫持云账号"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-65B"
region: "欧美 / 政府与智库"
date: "2025-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT29假冒外交官借加密聊天诱骗输入微软设备码劫持云账号

## 0. §四.4 界面诱骗一句话自检

> 受害者在微软官方设备码认证界面中，被WhatsApp或Signal上假冒外交人员发送的外部协作邀请话术诱导输入8位设备码并完成登录，导致企业M365账户被长期接管。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：欧美 / 政府与智库 ｜ **时间**：`2025-02`
- **核心摘要**：APT29（Midnight Blizzard）冒充美国国务院等机构外交人员，先在加密聊天中与目标实时沟通预热，再发邮件引导其打开微软官方设备码页面输入验证码，以无恶意链接的手法接管云端账户。

## 2. 端侧用户诱导行为链（四步法）

1. 通过WhatsApp或Signal冒充外交与研究机构人员建立对话 → 2. 约定发送微软外部协作或视频会议邀请并即时生成设备码 → 3. 诱导目标在微软官方认证页输入代码并完成身份验证 → 4. 攻击者获取持久令牌窃取邮件并展开横向渗透

## 3. 一手通报与诱骗话术原话

> I have just sent you an invitation to access the external M365 workspace; please enter the verification code to sign in.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

对政府及涉密机构强制启用抗钓鱼FIDO2安全密钥并阻断未授权的设备码认证流程，同时警惕外部聊天转入官方授权页的异常请求。

## 5. 一手核验信源

1. [Volexity: Multiple Russian Threat Actors Targeting Microsoft Device Code Authentication](https://www.volexity.com/blog/2025/02/13/multiple-russian-threat-actors-targeting-microsoft-device-code-authentication/)
