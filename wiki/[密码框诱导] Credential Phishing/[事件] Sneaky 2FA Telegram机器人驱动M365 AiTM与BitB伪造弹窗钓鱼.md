---
title: "[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2024-10 – 2025-11"
region: "全球企业与被入侵 WordPress 站点"
target_os: "Web / Microsoft 365"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024-10 – 2025-11 ｜ **主要波及地区**：全球企业与被入侵 WordPress 站点 ｜ **目标端侧**：Web / Microsoft 365 ｜ **关联组织/家族**：Sneaky Log 运营商（$200/月）

## 一、事件核心摘要

Sekoia 与 Push Security 披露，由全自动 Telegram 机器人售卖的 Sneaky 2FA 复用部分 W3LL OV6 认证代码，并于 2025 年 11 月新增浏览器中浏览器（BitB）HTML/CSS 伪造微软官方地址栏弹窗，显著提升端侧欺骗性。

## 二、4 阶段端侧诱骗与交互行为链

- 1. PDF 二维码/开放重定向引流：经 `Final Lien Waiver.pdf` 二维码或开放重定向导流至被入侵站点 `/auth/` 目录。
- 2. Cloudflare Turnstile 与反调试过滤：数据中心或 VPN 访问被重定向至维基百科，真实用户进入登录环节。
- 3. 伪造 BitB 弹窗收集账密：点击“Sign in with Microsoft”弹出带假微软地址栏的 HTML/CSS 窗口并提交至 `/validate`。
- 4. 实时拉取 2FA 窃取 Cookie：服务端直连微软 API 获取可用 MFA 方式完成认证并窃取会话 Cookie，随后跳转报错页掩饰。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- URL 特征：150 位随机字符路径 + `/index`、`/verify`、`/validate`、默认 `/auth/`；2025-11 集成 BitB。

## 四、一手权威报告逐字原话

> Sneaky 2FA is an Adversary-in-the-Middle phishing kit targeting Microsoft 365 accounts, seen since October 2024. It is sold as Phishing-as-a-Service by the Sneaky Log operator through a fully automated Telegram bot at $200 per month.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 检测页面 DOM 内嵌伪造浏览器标题栏/地址栏（BitB）的模拟 `login.microsoftonline.com` 弹窗。

## 六、一手权威信源

- [Sneaky 2FA: exposing a new AiTM Phishing-as-a-Service - Sekoia](https://www.sekoia.com/blog/sneaky-2fa-exposing-a-new-aitm-phishing-as-a-service)
- [Sneaky 2FA Phishing Kit Adds BitB Pop-ups - The Hacker News / Push Security](https://thehackernews.com/2025/11/sneaky-2fa-phishing-kit-adds-bitb-pop.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_HTML_SwissLawFirm_Excel_Firebase_TelegramBot_Phish_92f42c59|Web 定向瑞士律所 Excel 加密表钓鱼 HTML（Firebase 图床 + ip-api + Telegram Bot 实时回传实样）]]（`92f42c59dadb`，`Web`，永久落盘验证）
- [[samples/[sample] WebHTML_PhishKit_2026May_BackupUK71_CFFTelegram_5a5e9db9|[sample] WebHTML_PhishKit_2026May_BackupUK71_CFFTelegram_5a5e9db9（2026-05-07 控制流平坦化HTML钓鱼套件Backup_UK__71.html：124KB空静态DOM+整数数组动态解码+Telegram外传）]]（`sha256:5a5e9db94cd2` · 本地实样已落盘）
- [[samples/[sample] WebHTML_PhishKit_2026May_CoreJournalCFFTelegram_a0e40b9c|[sample] WebHTML_PhishKit_2026May_CoreJournalCFFTelegram_a0e40b9c（2026-05-08 控制流平坦化HTML钓鱼套件Core_Journal_Office_2028.html：数值数组动态解码+Telegram sendMessage凭据外传）]]（`sha256:a0e40b9c3895` · 本地实样已落盘）
