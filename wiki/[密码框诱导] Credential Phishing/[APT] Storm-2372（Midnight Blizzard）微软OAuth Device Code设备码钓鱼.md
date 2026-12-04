---
title: "[APT] Storm-2372（Midnight Blizzard）微软OAuth Device Code设备码钓鱼"
category: "密码框诱导"
hop: "Hop 28B"
active_period: "2024-08 – 2026-07"
region: "欧美、非洲与中东政府、NGO、国防、电信与能源"
target_os: "Microsoft 365 / Entra ID / WhatsApp / Signal / Teams"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - APT档案
  - 密码框诱导
  - "Hop 28B"
---

# [APT] Storm-2372（Midnight Blizzard）微软OAuth Device Code设备码钓鱼

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024-08 – 2026-07 ｜ **主要波及地区**：欧美、非洲与中东政府、NGO、国防、电信与能源 ｜ **目标端侧**：Microsoft 365 / Entra ID / WhatsApp / Signal / Teams ｜ **关联组织/家族**：Storm-2372（归因俄 Midnight Blizzard）

## 一、事件核心摘要

微软（2025-02 及 2026-07 更新）披露俄背景 Storm-2372 先在 WhatsApp/Signal/Teams 冒充知名人士建信，再发假 Teams 会议邀请将实时申请的微软 OAuth Device Code 伪装为“会议 ID”，诱使在官方 `microsoft.com/devicelogin` 输入完成 MFA，进而注册恶意设备窃取 Primary Refresh Token（PRT）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. IM 冒充名人破冰：在 WhatsApp、Signal 或 Teams 冒充知名人士与高价值目标套近乎。
- 2. 假 Teams 邀请嵌入设备码：发送会议邀请邮件，将实时生成的 OAuth Device Code 伪装成“会议 ID”。
- 3. 官方页面完成真实 MFA：目标在合法 `microsoft.com/devicelogin` 输入代码并亲自通过 MFA 认证。
- 4. 注册设备窃取 PRT 与检索邮箱：改用 Authentication Broker Client ID 获取 PRT，按 `password`/`ministry`/`gov` 等词搜索外传邮件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 合法滥用入口：`microsoft.com/devicelogin`；持久化升级：滥用 Microsoft Authentication Broker Client ID 获取 PRT。

## 四、一手权威报告逐字原话

> On the device code authentication page, the user is tricked into entering the code that the threat actor included as the ID for the fake Teams meeting invitation.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger/3B Agent: 当用户由外部聊天/邮件跳转至 `microsoft.com/devicelogin` 输入陌生“会议 ID”时弹出强警告。

## 六、一手权威信源

- [Storm-2372 conducts device code phishing campaign - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign/)
