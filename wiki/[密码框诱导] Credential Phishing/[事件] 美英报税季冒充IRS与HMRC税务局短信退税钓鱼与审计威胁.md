---
title: "[事件] 美英报税季冒充IRS与HMRC税务局短信退税钓鱼与审计威胁"
schema_version: "2.2"
hop: "Hop-36B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国/英国"
date: "2025-12"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-36B"
  - "RealWorldCase"
---

# [事件] 美英报税季冒充IRS与HMRC税务局短信退税钓鱼与审计威胁

## 1. 事件摘要与核心载体
英国 HMRC 2025 年 12 月披露过去 10 个月接报逾 135,500 起冒充税务局诈骗（含 29,000 起假退税与 4,800 余起 Self Assessment 诈骗，关停近 25,000 个虚假站点与号码）；美国 IRS 2026 年 Dirty Dozen 通告亦披露 2025 财年发现逾 600 个社媒冒充账号。骗子结合改号、AI 语音与二维码钓鱼套取银行信息或威胁立即补税。

## 2. 端侧交互行为链（4 阶段）
1. 报税季群发“未领取退税”或“欠税审计、立即逮捕”恐吓短信/邮件/AI 语音电话 → 2. 诱导扫描二维码、点击拼写近似的虚假税务域名或回拨假热线 → 3. 要求“核验账户”输入银行与身份信息，或威胁立即以礼品卡/转账补缴欠税 → 4. 盗刷银行账户、植入恶意软件或冒用身份盗领真实退税。

## 3. 权威披露原话与诱骗信号
> IRS 概括此类话术以 "now or else" 施压并要求 "verify" 账户或申领退税（官方通告未披露完整逐字原文）。

## 4. 3B Agent 端侧防御与检测要点
税务局不会通过短信外链、二维码或威胁逮捕的电话催缴税款；端侧严格拦截非官方 `.gov` / `.gov.uk` 域名冒充税务退税核验的页面。

## 5. 权威一手信源
- [GOV.UK / HMRC: 4,800 Self Assessment Scams Reported](https://www.gov.uk/government/news/4800-self-assessment-scams-reported)
- [IRS: Dirty Dozen Tax Scams for 2026](https://www.irs.gov/newsroom/dirty-dozen-tax-scams-for-2026-irs-reminds-taxpayers-to-watch-out-for-dangerous-threats)
