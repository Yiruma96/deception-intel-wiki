---
title: "[事件] 新加坡警方SPF年报冒充政府官员GOIS与恶意软件诈骗年损逾九亿新元"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "新加坡"
date: "2026-02"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41B"
  - "RealWorldCase"
---

# [事件] 新加坡警方SPF年报冒充政府官员GOIS与恶意软件诈骗年损逾九亿新元

## 1. 事件摘要与核心载体
新加坡警察部队（SPF）2025 年报披露，全年录得 41,974 起诈骗与网络犯罪、总损失 9.131 亿新元（单案中位损失升至 1,644 新元），其中 **81.8%** 为受害者受社会工程操纵自行转账；冒充金管局（MAS）/警方官员诈骗（GOIS）高居前五大损失类型（2024 年单年即失血至少 1.513 亿新元）。

## 2. 端侧交互行为链（4 阶段）
1. 陌生电话或 WhatsApp 视频冒充 SPF/MAS 官员并准确报出姓名或 NRIC 编号建立威慑 → 2. 虚构涉嫌洗钱或刑事调查要求配合“秘密核查” → 3. 诱导侧载非官方 APK、交出网银/Singpass 凭证，或自行向所谓“安全账户”转账/购加密货币 → 4. 资金经钱骡账户与加密渠道迅速转移。

## 3. 权威披露原话与诱骗信号
> Government officials will NEVER ask you to transfer money or disclose bank log-in details over a phone call.

## 4. 3B Agent 端侧防御与检测要点
新加坡官方绝不会在电话中要求转账或索要 Singpass/网银密码；端侧反诈可联动官方 ScamShield 数据库阻断高危来电、短信与非官方 APK 安装。

## 5. 权威一手信源
- [Singapore Police Force: Scams & Cybercrime Brief 2025](https://www.police.gov.sg/media-hub/police-life/2026/02/scams-and-cybercrime-fell-by-almost-a-quarter-in-2025)
- [SPF: Annual Scam and Cybercrime Brief 2025 (PDF)](https://www.police.gov.sg/docs/spf/SPF/Advisories/Scams/Annual-Scam-and-Cybercrime-Brief-2025.pdf)
