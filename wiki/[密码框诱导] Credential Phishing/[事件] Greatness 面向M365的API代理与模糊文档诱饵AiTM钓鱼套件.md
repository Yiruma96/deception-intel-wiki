---
title: "[事件] Greatness 面向M365的API代理与模糊文档诱饵AiTM钓鱼套件"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2022–2026"
region: "美国（>50%）、英、澳、南非、加拿大"
target_os: "Web / Microsoft 365"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] Greatness 面向M365的API代理与模糊文档诱饵AiTM钓鱼套件

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2022–2026 ｜ **主要波及地区**：美国（>50%）、英、澳、南非、加拿大 ｜ **目标端侧**：Web / Microsoft 365 ｜ **关联组织/家族**：Greatness PhaaS 运营团伙

## 一、事件核心摘要

Cisco Talos 首次披露并在 2026 年仍被 Push Security 观测活跃的 API 驱动型 M365 AiTM 套件，主打以模糊化 Word/Excel/PPT 文档为诱饵背景并自动预填受害者邮箱（Autograb），通过后端 API 实时中继认证并经 Telegram 回传会话 Cookie。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 共享文档附件/链接投递：以企业在线文档为幌子投递 HTML 附件或链接。
- 2. 模糊文档+定制企业登录页：浏览器加载模糊文档与旋转动画，自动预填邮箱并拉取目标组织真实 Logo。
- 3. API 实时代理认证：将输入的密码与真实 MFA 挑战经服务商 API 实时中继至微软认证系统。
- 4. 窃取 Cookie 实时回传：认证通过后提取有效会话 Cookie 经 Telegram 机器人或面板即时推送给攻击者。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 重点受害区：美国占比超 50%；技术特征：Autograb 邮箱预填 + 模糊 Office 文档背景 + 后端认证代理 API。

## 四、一手权威报告逐字原话

> The phishing kit and API work as a proxy to the Microsoft 365 authentication system, performing a “man-in-the-middle” attack and stealing the victim's authentication credentials or cookies.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别含模糊 Office 文档背景且在非官方域弹出预填邮箱的 M365 密码框。

## 六、一手权威信源

- [New phishing-as-a-service tool “Greatness” already seen in the wild - Cisco Talos](https://blog.talosintelligence.com/new-phishing-as-a-service-tool-greatness-already-seen-in-the-wild/)
- [FlowerStorm & Active PhaaS Landscape (Greatness tracking) - Push Security](https://pushsecurity.com/threat-intelligence/flowerstorm)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_SVG_ClosureForm_FakeMIME_Mobilead_SSO_Redirect_202510_ce52c113|Web 2025-10 closure form.svg（伪造随机 MIME 类型 + 双层 Base64 + 越南 SSO 开放重定向钓鱼实样）]]（`ce52c1135d67`，`Web`，永久落盘验证）
