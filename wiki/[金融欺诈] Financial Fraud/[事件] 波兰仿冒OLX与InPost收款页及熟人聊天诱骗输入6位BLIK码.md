---
title: "[事件] 波兰仿冒OLX与InPost收款页及熟人聊天诱骗输入6位BLIK码"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61A"
region: "波兰"
date: "2025-09"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 波兰仿冒OLX与InPost收款页及熟人聊天诱骗输入6位BLIK码

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿OLX/InPost收款网页支付框或假熟人聊天框中被诱导提交6位BLIK付款码，随后在手机银行确认弹窗中未核对商户即点击确认，导致资金秒级被盗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：波兰 ｜ **时间**：`2025-09`
- **核心摘要**：攻击者一方面冒充OLX买家经WhatsApp发送高仿OLX或InPost收款网页（仅激活BLIK支付项），另一方面盗号冒充熟人求助，诱导受害者在手机银行生成并提交6位BLIK付款码且确认弹窗，实现秒级盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充OLX买家发假InPost收款页或盗号冒充熟人紧急借钱 → 2. 诱导受害者在手机银行生成6位BLIK码并填入假网页或聊天框 → 3. 攻击者立即在ATM或网店发起扣款触发手机银行确认弹窗 → 4. 受害者未核对金额与商户即点击确认导致资金秒级被盗

## 3. 一手通报与诱骗话术原话

> Spreparowane witryny teoretycznie oferują kilka opcji płatności, jednak aktywna jest wyłącznie płatność przez BLIK.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿在外链收款网页或未语音核实的聊天中提供6位BLIK码，并在手机银行确认弹窗中严格核对交易金额与收款方。

## 5. 一手核验信源

1. [Podsumowanie Miesiąca CERT Polska / CSIRT NASK nr 1/2025 - CERT Polska](https://cert.pl/uploads/docs/Podsumowanie_CSIRT_NASK_2025_09.pdf)
2. [Annual report 2025 from the actions of CERT Polska](https://cert.pl/en/uploads/docs/Report_CP_2025.pdf)
