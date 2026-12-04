---
title: "[事件] Xenomorph v3 Zombinder捆绑与RUM引擎全自动ATS转账木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2022–2024"
region: "欧美及全球 400+ 金融机构与加密钱包"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] Xenomorph v3 Zombinder捆绑与RUM引擎全自动ATS转账木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2022–2024 ｜ **主要波及地区**：欧美及全球 400+ 金融机构与加密钱包 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Hadoken Security Group

## 一、事件核心摘要

ThreatFabric 披露的 Xenomorph v3 借 Zombinder 将载荷捆绑进合法换算器 `CoinCalc` 并伪装 `Play Protect` 更新包分发，内置可编程自动化引擎 RUM，可无人值守自动查余额、拉起 Google Authenticator 偷取 6 位动态码并填单确认转账，打通感染到套现全自动闭环。

## 二、4 阶段端侧诱骗与交互行为链

- 1. Zombinder 合法应用捆绑：将恶意安装器与正常应用 `CoinCalc` 捆绑，诱导安装伪装 `Play Protect` 的“更新”。
- 2. 覆盖与 WebView Cookie 窃取：获无障碍权限后投放钓鱼覆盖层并经 `CookieManager` 窃取 `sessionid`。
- 3. RUM 自动抓取 2FA 令牌：按 JSON 条件脚本自动打开 Google Authenticator 提取 6 位动态码并拦截短信。
- 4. 无人值守全自动 ATS 盗转：无需人工介入即可自动查余额、填单、过 MFA 并确认资金划出。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 捆绑体 `CoinCalc` SHA-256：`15e3c87290957590dbaf4522645e92933b8f0187007468045a5bd102c47ea0f4`；载荷 `com.great.calm` SHA-256：`9ce2ad40f3998860ca1ab21d97ea7346bf9d26ff867fc69c4d005c477c67a899`。

## 四、一手权威报告逐字原话

> With these new features, Xenomorph is now able to completely automate the whole fraud chain, from infection to funds exfiltration, making it one of the most advanced and dangerous Android Malware trojans in circulation.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截第三方无障碍服务自动跨应用读取 Google Authenticator 界面并回填至金融 App。

## 六、一手权威信源

- [Xenomorph v3: a new variant with ATS targeting more than 400 institutions - ThreatFabric](https://www.threatfabric.com/blogs/xenomorph-v3-a-new-variant-with-ats-targeting-more-than-400-institutions)
