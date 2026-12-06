---
title: "[APT] Storm-2372借Teams邀请诱骗微软设备码页面授权接管账号"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-65B"
region: "全球 / 欧美"
date: "2025-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Storm-2372借Teams邀请诱骗微软设备码页面授权接管账号

## 0. §四.4 界面诱骗一句话自检

> 受害者在真实的微软官方设备码登录网页上，被伪造的Teams会议邀请与8位会议码话术诱导输入设备码并点击确认，将M365会话令牌授权给了攻击者。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 欧美 ｜ **时间**：`2025-02`
- **核心摘要**：Storm-2372长期伪装知名人士发送高仿Teams与加密聊天邀请，诱导目标前往microsoft.com/devicelogin官方页面输入攻击者预生成的设备码，绕过常规密码拦截直接窃取M365访问与刷新令牌。

## 2. 端侧用户诱导行为链（四步法）

1. 在即时通讯中冒充熟人建立信任并发送Teams会议邀请 → 2. 提供实效15分钟的OAuth设备码谎称会议验证码 → 3. 诱导目标在微软官方devicelogin页面输码并完成MFA确认 → 4. 攻击者轮询获取访问令牌并接管企业邮箱与云端数据

## 3. 一手通报与诱骗话术原话

> Please enter this code on microsoft.com/devicelogin to join the secure Teams meeting.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在企业身份平台通过条件访问策略禁用非必要的OAuth设备码登录流，并告诫员工绝不在设备码页面输入他人发来的验证码。

## 5. 一手核验信源

1. [Microsoft Security Blog: Storm-2372 conducts device code phishing campaign](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign/)
