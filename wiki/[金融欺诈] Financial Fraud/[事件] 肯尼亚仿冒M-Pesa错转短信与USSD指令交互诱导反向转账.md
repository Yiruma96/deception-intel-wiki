---
title: "[事件] 肯尼亚仿冒M-Pesa错转短信与USSD指令交互诱导反向转账"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-64A"
region: "肯尼亚"
date: "2024-02"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 肯尼亚仿冒M-Pesa错转短信与USSD指令交互诱导反向转账

## 0. §四.4 界面诱骗一句话自检

> 受害者在手机M-Pesa钱包转账界面或USSD拨号交互界面，被假错转退款或冒充Safaricom客服解封线路的话术诱导输入指令及M-Pesa PIN完成反向转账。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：肯尼亚 ｜ **时间**：`2024-02`
- **核心摘要**：肯尼亚运营商Safaricom持续预警M-Pesa假错转退款与假客服USSD欺诈，骗子先用个人号码发伪造入账短信，再致电催促受害者在M-Pesa菜单或USSD界面输入特定指令与PIN码将资金转出。

## 2. 端侧用户诱导行为链（四步法）

1. 骗子用普通手机号发送伪造M-Pesa到账短信并致电谎称误转求退款 → 2. 或冒充Safaricom客服谎称号码重复注册威胁停机诱导拨打USSD指令 → 3. 受害者在未核实真实余额下进入M-Pesa或USSD交互界面输入PIN确认 → 4. 账户资金被直接反向转入骗子钱包或导致SIM卡与线路被劫持

## 3. 一手通报与诱骗话术原话

> Do not press any codes on your phone as directed by anyone allegedly from Safaricom. You could block your line or send money to a conman.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿轻信个人号码发来的M-Pesa到账短信或按陌生来电拨打USSD指令，核实真实余额前绝不退款，并转发涉诈短信至333举报。

## 5. 一手核验信源

1. [M-PESA Fraud | ATM Fraud | Fake Reversal SMS (Safaricom)](https://www.safaricom.co.ke/fraud-awareness/m-pesa-fraud)
2. [Tips For Staying Safe | Official Safaricom Contacts (Safaricom)](https://www.safaricom.co.ke/fraud-awareness/tips-tricks)
