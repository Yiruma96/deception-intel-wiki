---
title: "[事件] 德国通报Kleinanzeigen假安全支付页诱导PushTAN案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68A"
region: "德国"
date: "2025-09"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 德国通报Kleinanzeigen假安全支付页诱导PushTAN案

## 0. §四.4 界面诱骗一句话自检

> 二手卖家在高仿Kleinanzeigen平台Sicher bezahlen担保收款网页及手机银行PushTAN弹窗界面，被验证收款账户以解冻货款的话术诱导填写卡密并批准扣款授权。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：德国 ｜ **时间**：`2025-09`
- **核心摘要**：假买家在德国Kleinanzeigen谎称已通过Sicher bezahlen付款，发链接诱导卖家在高仿收款页填卡密或网银凭据，并在手机端批准PushTAN扣款授权。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者在Kleinanzeigen联系卖家谎称已通过官方Sicher bezahlen完成付款 → 2. 通过聊天或二维码发送仿冒平台担保收款页面的外部钓鱼链接 → 3. 诱导卖家在假收款页输入信用卡号或网银登录信息以所谓验证收款资格 → 4. 后台发起大额扣款并诱导卖家在手机PushTAN应用中点击放行授权

## 3. 一手通报与诱骗话术原话

> Bei echten Zahlungsdiensten bekommen Sie Geld, ohne dafür etwas bestätigen zu müssen.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应在二手交易聊天外跳网页索取银行卡CVV或触发手机PushTAN转账放行通知时，明确提示收款无需输入卡密或批准扣款TAN。

## 5. 一手核验信源

1. [Betrug mit Kleinanzeigen: Diese Maschen sollten Sie kennen - Verbraucherzentrale](https://www.verbraucherzentrale.de/wissen/digitale-welt/onlinehandel/betrug-mit-kleinanzeigen-diese-maschen-sollten-sie-kennen-110389)
2. [Datendiebstahl durch Phishing & Co.: So schützen Sie sich! - BaFin](https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/finanzbetrug-erkennen/datendiebstahl/datendiebstahl.html)
