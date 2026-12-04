---
title: "[事件] 英国授权推送支付APP诈骗年损4.5亿英镑与PSR强制赔付新规首年返还88%"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "英国"
date: "2026-02"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41B"
  - "RealWorldCase"
---

# [事件] 英国授权推送支付APP诈骗年损4.5亿英镑与PSR强制赔付新规首年返还88%

## 1. 事件摘要与核心载体
UK Finance《2025 欺诈报告》显示英国授权推送支付（APP）诈骗年损 4.507 亿英镑（投资类占最大份额 1.444 亿英镑且增 34%，70% 案件始于线上平台）；英国支付系统监管局（PSR）强制赔付新规生效首 12 个月内，范围内 APP 诈骗赔付率高达 **88%（返还 1.73 亿英镑）**，倒逼银行端侧风控前置拦截。

## 2. 端侧交互行为链（4 阶段）
1. 经社交平台虚假投资/购物广告或冒充银行/警方来电触达受害者 → 2. 虚构高息基金或“账户遇险须转移至安全账户”制造紧迫心理 → 3. 诱导受害者亲自登录网银并忽略银行风控提示，主动发起 Faster Payments 快速转账 → 4. 资金瞬时进入钱骡账户拆解洗钱（新规由付款行与收款行共担赔付倒逼治理）。

## 3. 权威披露原话与诱骗信号
> In the first twelve months of our policy, reimbursement rates were high with 88% of the money lost to APP scams (in scope of the policy) returned to victims, equalling £173m.

## 4. 3B Agent 端侧防御与检测要点
银行端侧在用户发起大额陌生收款人快速转账前应嵌入动态欺诈语境质询与延迟冷静期，切断社会工程诱导下的冲动转账。

## 5. 权威一手信源
- [UK Finance: Annual Fraud Report 2025 Press Release](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2025-press-release)
- [UK PSR: 2024 APP Scam Performance Data (PDF)](https://www.psr.org.uk/media/b50p3mlm/psr-2024-app-scam-performance-data-february-2026.pdf)
