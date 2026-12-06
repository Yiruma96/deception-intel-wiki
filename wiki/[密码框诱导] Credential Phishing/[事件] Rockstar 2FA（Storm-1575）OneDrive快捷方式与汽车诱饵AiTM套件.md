---
title: "[事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2023年底 – 2025"
region: "全球跨行业 M365 用户"
target_os: "Web / Microsoft 365"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2023年底 – 2025 ｜ **主要波及地区**：全球跨行业 M365 用户 ｜ **目标端侧**：Web / Microsoft 365 ｜ **关联组织/家族**：Storm-1575（DadSec / Phoenix 迭代版）

## 一、事件核心摘要

Trustwave SpiderLabs 披露的 Rockstar 2FA（微软追踪为 Storm-1575）系 DadSec/Phoenix 升级版，2024 年 5 月起在 urlscan.io 录得逾 5,000 次命中，滥用 OneDrive `.url` 快捷方式、Cloudflare R2 与 AES-CBC 前端解密，对扫描流量返回“汽车主题”诱饵页。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 可信云文档投递 FUD 链接：借 OneDrive `.url` 快捷方式、OneNote、PDF 二维码或合法营销平台发送链接。
- 2. Cloudflare Turnstile 反爬过滤：先完成人机验证再触发内嵌 JS 执行 AES-CBC 解密获取中继域。
- 3. 动态分流与零字号混淆：服务端校验 IP，对扫描器返回汽车主题诱饵页，对真实目标渲染零字号混淆高仿 M365 登录页。
- 4. 实时中继窃取 Cookie：捕获账密与 MFA 响应后窃取有效 2FA 会话 Cookie，经 Telegram 机器人分发（$200/两周）。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 追踪编号：Storm-1575；urlscan.io 命中 5,000+；反分析特征：汽车主题诱饵页 + AES-CBC 前端解密。

## 四、一手权威报告逐字原话

> We have associated this campaign with a phishing kit called Rockstar 2FA, which is an updated version of the DadSec/Phoenix phishing kit.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 拦截 OneDrive `.url` 快捷方式跳转并执行前端 AES-CBC 解密渲染登录表单的页面。

## 六、一手权威信源

- [Rockstar 2FA: A Driving Force in Phishing-as-a-Service (PaaS) - Trustwave SpiderLabs](https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/rockstar-2fa-a-driving-force-in-phishing-as-a-service-paas/)
- [Rockstar 2FA Noteworthy Email Campaigns - Trustwave SpiderLabs](https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/rockstar-2fa-phishing-as-a-service-paas-noteworthy-email-campaigns/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_SVG_ACHStub_KratosKit_DoubleClick_OpenRedirect_202508_25657c17|Web 2025-08 ACHStub_XNZSCHPTIF.svg（Kratos 钓鱼套件残码 + Google DoubleClick 广告开放重定向实样）]]（`25657c170ef4`，`Web`，永久落盘验证）
