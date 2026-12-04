---
title: "[事件] FlowerStorm 承接Rockstar 2FA的M365短路径多步API钓鱼集群"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2024-10 – 2026"
region: "全球企业 M365 用户（2026 年 79.7% 域为 `.de`）"
target_os: "Web / Microsoft 365"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] FlowerStorm 承接Rockstar 2FA的M365短路径多步API钓鱼集群

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2024-10 – 2026 ｜ **主要波及地区**：全球企业 M365 用户（2026 年 79.7% 域为 `.de`） ｜ **目标端侧**：Web / Microsoft 365 ｜ **关联组织/家族**：FlowerStorm（ODx / SCGX02）

## 一、事件核心摘要

Push Security 与 Darktrace 披露的 FlowerStorm 承接了 Rockstar 2FA 停摆后的庞大市场，至 2026 年持续保持高突破率并出现与 Kali365 设备代码钓鱼交叠；其落地 URL 呈 5 位混合短路径（如 `/4ap74/`），经多步 PHP 接口完成租户伪装与 Cookie 窃取。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 词拼接域名+5 位短路径投递：2026 年多使用 2–4 个英文词拼接的 `.de` 域名（如 `trusteddigitalbase.de/4ap74/`）。
- 2. Turnstile / 伪造 CAPTCHA 关卡：先过 Cloudflare Turnstile（2026 夏起部分改用自研假验证码）过滤爬虫。
- 3. 多步 POST 握手拉取品牌：前端向随机 PHP 接口依次发送 `do=user-check`、`do=check`（拉取企业 Logo）与 `do=login`（Base64 密码）。
- 4. 轮询完成 2FA 窃取会话：经 `do=verify` 与 `do=checkVerify` 轮询窃取已认证会话 Cookie 并回传 Quantum Panel v4.0。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 2026 年 `.de` 域名占比 79.7%；路径示例：`/4ap74/`、`/KACn8/`；API 参数：`do=user-check`/`do=login`/`do=checkVerify`。

## 四、一手权威报告逐字原话

> FlowerStorm is a phishing as a service platform that bypasses MFA on Microsoft 365 accounts. It was first named in October 2024 and has accounted for a significant proportion of the phishing landscape since then.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别短路径落地页中向非官方 PHP 端点发送 `do=login`/`do=checkVerify` 的伪造 M365 交互序列。

## 六、一手权威信源

- [FlowerStorm phishing kit analysis - Push Security](https://pushsecurity.com/threat-intelligence/flowerstorm)
- [From Rockstar2FA to FlowerStorm - Darktrace](https://www.darktrace.com/blog/from-rockstar2fa-to-flowerstorm-investigating-a-blooming-phishing-as-a-service-platform)
