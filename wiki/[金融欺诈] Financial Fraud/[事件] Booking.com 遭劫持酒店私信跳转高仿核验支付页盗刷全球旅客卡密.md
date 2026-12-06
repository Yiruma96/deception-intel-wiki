---
title: "[事件] Booking.com 遭劫持酒店私信跳转高仿核验支付页盗刷全球旅客卡密"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-62B"
region: "Europe / Global"
date: "2023-12"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] Booking.com 遭劫持酒店私信跳转高仿核验支付页盗刷全球旅客卡密

## 0. §四.4 界面诱骗一句话自检

> 旅客在Booking.com官方站内信跳转的高仿信用卡核验支付页中，被“24小时内不验证信用卡将取消预订”紧迫话术诱导输入真实卡号与CVV安全码遭盗刷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Europe / Global ｜ **时间**：`2023-12`
- **核心摘要**：攻击者先窃取酒店的 Booking.com 商户后台权限，再通过平台官方站内信向真实订单旅客发送含准确入住信息的催告消息，声称需在 24 小时内点击链接“验证信用卡以保留预订”，将旅客引至高仿支付页盗刷卡片。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者借被控酒店后台通过官方站内信私聊旅客 → 2. 消息附带真实订单号并威胁超时取消预订 → 3. 跳转高仿 Booking.com 信用卡核验表单页 → 4. 受害者填写卡号与 CVV 完成盗刷

## 3. 一手通报与诱骗话术原话

> On the fake Booking.com page, the client of the hacked hotel is asked to enter their card number to reconfirm the reservation.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器应对站内信跳出的非官方域名信用卡表单触发高危金融欺诈提示，用户须通过酒店公开电话独立核实付款要求。

## 5. 一手核验信源

1. [Hacked hotel accounts on Booking.com - scam - Kaspersky](https://www.kaspersky.com/blog/booking-com-hacked-hotel-accounts-scam-customers/50109/)
2. [Booking.com breach gives scammers what they need to target guests - Malwarebytes](https://www.malwarebytes.com/blog/data-breaches/2026/04/booking-com-breach-gives-scammers-what-they-need-to-target-guests)
