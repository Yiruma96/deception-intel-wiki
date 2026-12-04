---
title: "[事件] MFA Fatigue（推送轰炸）叠加WhatsApp冒充IT攻破企业内网案"
category: "高危权限诱导"
hop: "Hop 31A"
active_period: "2022–2026"
region: "欧美及全球企业（12 个月超 38.2 万次攻击）"
target_os: "移动端 MFA 验证器 App / WhatsApp"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 31A"
---

# [事件] MFA Fatigue（推送轰炸）叠加WhatsApp冒充IT攻破企业内网案

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2022–2026 ｜ **主要波及地区**：欧美及全球企业（12 个月超 38.2 万次攻击） ｜ **目标端侧**：移动端 MFA 验证器 App / WhatsApp ｜ **关联组织/家族**：LAPSUS$ / Scattered Spider / APT29 等

## 一、事件核心摘要

CISA（T1621）与微软遥测数据显示，单一 12 个月周期内即监测到超 382,000 次 MFA 推送疲劳攻击（约 1% 受害者最终误点批准）：攻击者手握泄露企业账密在夜间高频发起登录轰炸推送，再通过 WhatsApp 冒充公司 IT 诱使员工点击“批准”以停止弹窗，进而接管内网。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 购入有效企业账密：从窃密木马日志或暗网凭据库获取员工有效 VPN/SSO 账号密码。
- 2. 夜间脚本高频推送轰炸：连续数十分钟触发手机 MFA 推送通知制造严重烦躁与干扰。
- 3. WhatsApp 冒充 IT 诱点批准：私信员工谎称“系统故障导致推送异常，点一次 Approve 即可停止”。
- 4. 绑定新 MFA 设备横向渗透：一旦误点批准，立即注册攻击者验证器并深入内网。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- MITRE 技术：`T1621`；微软遥测：单年 >382,000 次 MFA 疲劳攻击，约 1% 转化率。

## 四、一手权威报告逐字原话

> MFA fatigue, also known as “push bombing,” occurs when a cyber threat actor bombards a user with mobile application push notifications until the user either approves the request by accident or out of annoyance with the nonstop notifications.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 检测短时间内密集收到 MFA 推送并伴随陌生 WhatsApp/短信自称 IT 要求点批准时立即阻断并建议开启数字匹配（Number Matching）。

## 六、一手权威信源

- [Implementing Number Matching in MFA Applications - CISA Fact Sheet (PDF)](https://www.cisa.gov/sites/default/files/publications/fact-sheet-implement-number-matching-in-mfa-applications-508c.pdf)
- [MFA Fatigue Attacks Telemetry Analysis - Guardio](https://guard.io/blog/mfa-fatigue-attacks-login-approval-requests-warning-sign)
