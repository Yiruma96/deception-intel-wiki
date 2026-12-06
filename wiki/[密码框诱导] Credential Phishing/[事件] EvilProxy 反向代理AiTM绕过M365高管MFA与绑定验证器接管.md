---
title: "[事件] EvilProxy 反向代理AiTM绕过M365高管MFA与绑定验证器接管"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2022–2025"
region: "欧美及全球逾 100 家大型企业"
target_os: "Web / Microsoft 365 / Apple / Google"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] EvilProxy 反向代理AiTM绕过M365高管MFA与绑定验证器接管

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2022–2025 ｜ **主要波及地区**：欧美及全球逾 100 家大型企业 ｜ **目标端侧**：Web / Microsoft 365 / Apple / Google ｜ **关联组织/家族**：EvilProxy PhaaS 生态

## 一、事件核心摘要

Proofpoint 与 Sekoia 披露，反向代理 AiTM 套件 EvilProxy 至 2025 年仍位列全球最活跃云账号接管（ATO）工具前列，借开放重定向仿冒 Concur/DocuSign 精准狙击企业 C 级高管，截获会话 Cookie 后立即在 `My Sign-Ins` 绑定攻击者自控 MFA 设备。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 可信品牌与开放重定向引流：仿冒 Concur Solutions、DocuSign 或 Adobe Sign 邮件，利用 `youtube.com`/`indeed.com` 等开放重定向跳转。
- 2. 反扫描过滤与企业定制页：执行地理/爬虫过滤后展示动态匹配目标企业 Logo 的反向代理 M365 登录页。
- 3. 实时中继账密与 MFA：将密码及非抗钓鱼 MFA（短信/OTP/推送）实时代理至真实身份提供商。
- 4. Cookie 接管与 MFA 持久化：截获已认证会话 Cookie 秒级接管邮箱，并绑定攻击者验证器实现长期潜伏。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装品牌：Concur、DocuSign、Adobe Sign、M365；特征：多跳开放重定向 + 反向代理实时会话劫持。

## 四、一手权威报告逐字原话

> Threat actors utilized EvilProxy - a phishing tool based on a reverse proxy architecture, which allows attackers to steal MFA-protected credentials and session cookies.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 拦截非 `login.microsoftonline.com` 域名渲染企业 M365 品牌登录框；3B Agent: 检测多跳开放重定向携带编码邮箱参数。

## 六、一手权威信源

- [Cloud Account Takeover Campaign Leveraging EvilProxy Targets Top-Level Executives - Proofpoint](https://www.proofpoint.com/us/blog/email-and-cloud-threats/cloud-account-takeover-campaign-leveraging-evilproxy-targets-top-level)
- [Global analysis of Adversary-in-the-Middle phishing threats - Sekoia](https://www.sekoia.com/blog/global-analysis-of-adversary-in-the-middle-phishing-threats)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_SVG_AiTM_FullViewport_Iframe_FakeLCP_Comments_202507_956e28af|Web 2025-07 AiTM 全视口 foreignObject-iframe SVG（伪装 CMS/LCP 注释 + 315ms 延迟定向钓鱼实样）]]（`956e28af0e42`，`Web`，永久落盘验证）
