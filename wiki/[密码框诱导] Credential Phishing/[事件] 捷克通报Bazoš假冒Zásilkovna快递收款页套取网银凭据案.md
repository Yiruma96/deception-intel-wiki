---
title: "[事件] 捷克通报Bazoš假冒Zásilkovna快递收款页套取网银凭据案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-68A"
region: "捷克"
date: "2026-01"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 捷克通报Bazoš假冒Zásilkovna快递收款页套取网银凭据案

## 0. §四.4 界面诱骗一句话自检

> 二手卖家在伪造的Zásilkovna或捷克邮政收款网关及高仿网银登录界面，被假买家谎称已付货款需登录网银确认入账的话术诱导填入网银凭据并在手机端批准扣款。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：捷克 ｜ **时间**：`2026-01`
- **核心摘要**：攻击者在捷克Bazoš与Vinted假装买家提出用Zásilkovna或捷克邮政取件，向卖家发送高仿收款与网银登录页，诱导输入凭据并在手机银行确认扣款转账。

## 2. 端侧用户诱导行为链（四步法）

1. 假买家在Bazoš或Vinted联系卖家谎称自行预约Zásilkovna或捷克邮政快递员上门取件 → 2. 向卖家发送伪造的物流代收货款结算链接声称点击即可领取商品款项 → 3. 页面展示高仿支付网关与捷克各大银行登录入口诱导卖家填写银行卡或网银凭据 → 4. 攻击者后台发起转出交易并诱导卖家在手机银行密钥应用中误点确认完成盗转

## 3. 一手通报与诱骗话术原话

> Stránka na první pohled vypadala jako legitimní stránka banky a tak jsem do ní vyplnil/a své citlivé bankovní údaje.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对即时通讯外链打开的物流代收款网关进行欺诈识别，拦截任何以收款入账为名要求卖家登录网银或批准手机银行扣款密钥的行为。

## 5. 一手核验信源

1. [Stal/a jsem se obětí v bazarovém podvodu - Portál NÚKIB](https://portal.nukib.gov.cz/verejnost-obcan/stala-jsem-se-obeti-v-bazarovem-podvodu)
2. [Upozorňujeme na podvodné platební metody - Zásilkovna](https://www.zasilkovna.cz/blog/upozornujeme-na-podvodne-platebni-metody)
