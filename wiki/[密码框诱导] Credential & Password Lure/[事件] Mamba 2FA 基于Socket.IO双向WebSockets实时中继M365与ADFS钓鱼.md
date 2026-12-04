---
title: "[事件] Mamba 2FA 基于Socket.IO双向WebSockets实时中继M365与ADFS钓鱼"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2023-11 – 2025"
region: "全球企业 M365 租户"
target_os: "Web / Entra ID / AD FS / 第三方 SSO"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] Mamba 2FA 基于Socket.IO双向WebSockets实时中继M365与ADFS钓鱼

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2023-11 – 2025 ｜ **主要波及地区**：全球企业 M365 租户 ｜ **目标端侧**：Web / Entra ID / AD FS / 第三方 SSO ｜ **关联组织/家族**：Mamba 2FA PhaaS（$250/30天）

## 一、事件核心摘要

Sekoia 披露的企业级 AiTM 套件 Mamba 2FA 采用“短寿命轮换链接域（`/{m,n,o}/?{Base64}`）+ 长寿命中继域”双层架构，通过 Socket.IO（WebSockets）与商用代理实时中继 Entra ID、AD FS 与第三方 SSO 凭据及 MFA。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 隐匿重定向附件/云存储投递：邮件附 HTML 或指向 Cloudflare R2/IPFS，自动携带预填邮箱。
- 2. 反沙箱校验与空壳注入：链接域检测异常即跳 `google.com/404/`，正常访客加载空壳 HTML 与 Socket.IO 脚本。
- 3. WebSockets 实时中继认证：端侧输入的账密与 OTP/推送经 WebSockets 同步至中继端，再经商用代理请求微软/AD FS。
- 4. `s2c_cookies` 收割回传：捕获会话 Cookie 后将受害者重定向至正常页面，同步经 Telegram 机器人秒级回传。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- URL 模式：`/{m,n,o}/?{Base64}`；通信库：Socket.IO；关键事件：`s2c_cookies`；订阅价：$250/30 天。

## 四、一手权威报告逐字原话

> Mamba 2FA is an Adversary-in-the-Middle phishing kit targeting Microsoft 365, sold as a service since at least March 2024. Phishing pages use the Socket.IO library to relay credentials and MFA inputs to a backend in real time.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/HSDR: 检测非官方认证页面建立 WebSockets 长连接并同步传输密码与 MFA 表单字段。

## 六、一手权威信源

- [Mamba 2FA: A new contender in the AiTM phishing ecosystem - Sekoia](https://www.sekoia.com/blog/mamba-2fa-a-new-contender-in-the-aitm-phishing-ecosystem)
