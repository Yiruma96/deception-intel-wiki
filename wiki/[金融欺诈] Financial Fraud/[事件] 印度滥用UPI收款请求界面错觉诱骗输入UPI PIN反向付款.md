---
title: "[事件] 印度滥用UPI收款请求界面错觉诱骗输入UPI PIN反向付款"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61A"
region: "印度"
date: "2024-02"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 印度滥用UPI收款请求界面错觉诱骗输入UPI PIN反向付款

## 0. §四.4 界面诱骗一句话自检

> 受害者在印度UPI支付应用的Collect Request请求界面中，被“输入UPI PIN即可接收转账/退款”备注话术与方向错觉诱导点击接受并输PIN，实为向骗子反向付款。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：印度 ｜ **时间**：`2024-02`
- **核心摘要**：诈骗者滥用印度统一支付接口UPI的“收款请求（Collect Request）”功能，伪装买家或退款客服向受害者发送附带“输入PIN领取款项”备注的扣款请求，利用界面方向错觉诱骗输PIN完成反向付款。

## 2. 端侧用户诱导行为链（四步法）

1. 假买家或客服声称将通过UPI向受害者转账或退款 → 2. 在UPI内发送反向“Collect Request”并附诱导性收款文案 → 3. 受害者误信界面提示点击接受并输入UPI PIN确认 → 4. 资金瞬间从受害者绑定银行账户扣除转入骗子账户

## 3. 一手通报与诱骗话术原话

> Misuse the 'collect request' feature of UPI by sending fake payment requests with messages like 'Enter your UPI PIN' to receive money.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在UPI体系中接收资金永远无需扫描二维码或输入UPI PIN，遇提示输入PIN的请求界面一律视为扣款并立即拒绝。

## 5. 一手核验信源

1. [RBI Press Release: Safe Digital Banking Practices - Reserve Bank of India](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=53185)
2. [Financial Awareness Messages (FAME) - Reserve Bank of India](https://www.rbi.org.in/commonman/images/FAME202426022024.pdf)
