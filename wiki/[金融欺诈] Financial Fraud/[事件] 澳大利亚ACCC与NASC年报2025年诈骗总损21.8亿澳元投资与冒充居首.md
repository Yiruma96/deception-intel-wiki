---
title: "[事件] 澳大利亚ACCC与NASC年报2025年诈骗总损21.8亿澳元投资与冒充居首"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "澳大利亚"
date: "2026-03"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41B"
  - "RealWorldCase"
---

# [事件] 澳大利亚ACCC与NASC年报2025年诈骗总损21.8亿澳元投资与冒充居首

## 1. 事件摘要与核心载体
澳洲 ACCC 与国家反诈中心（NASC）2026 年 3 月联合报告显示，2025 年澳民众提交 481,523 起诈骗举报、总损失达 **21.8 亿澳元**（同比增 7.8%），前五大损失依次为投资诈骗（8.377 亿澳元）、支付重定向（1.668 亿）、恋爱杀猪盘（1.399 亿）、钓鱼（9,760 万）与远程控制诈骗（6,990 万）；同期电信商拦截近 5 亿通诈骗电话。

## 2. 端侧交互行为链（4 阶段）
1. 结合 AI 逼真钓鱼页、冒充政府/银行短信来电或社媒投资广告触达目标 → 2. 制造紧迫恐慌或情感信任，诱导点击仿冒域名、安装远控软件或加入投资群 → 3. 引导向虚假交易平台、篡改收款账户或加密钱包汇款 → 4. 跨境团伙迅速转移资金并销毁基础设施。

## 3. 权威披露原话与诱骗信号
> In 2025, Australians made a combined total of 481,523 scam reports across these institutions. Of these, 274,577 reports involved financial losses totalling $2.18 billion.

## 4. 3B Agent 端侧防御与检测要点
澳洲“电信拦截 + 平台 URL 快速下架 + 银行收款人姓名校验”的跨层联防架构值得借鉴；端侧 Agent 重点防御远控软件安装与支付重定向异常。

## 5. 权威一手信源
- [ACCC: Annual Scam Losses Exceed $2 Billion in 2025](https://www.accc.gov.au/media-release/continued-action-critical-to-combat-fraud-as-annual-scam-losses-exceed-2-billion)
- [Australia NASC: Targeting Scams Report 2025 (PDF)](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)
