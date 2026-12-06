---
title: "[事件] 荷兰仿冒Marktplaats与Tikkie一欧分验证钓鱼页盗取网银"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "荷兰"
date: "2026-02"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 荷兰仿冒Marktplaats与Tikkie一欧分验证钓鱼页盗取网银

## 0. §四.4 界面诱骗一句话自检

> 二手卖家在WhatsApp收到的高仿Tikkie与伪造荷兰网银登录界面中，被“1欧分验证身份”话术诱导输入网银账号密码，导致账户资金被实时盗空。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：荷兰 ｜ **时间**：`2026-02`
- **核心摘要**：诈骗者假冒Marktplaats二手买家，谎称需核验卖家身份，经WhatsApp发送高仿Tikkie“1欧分”付款链接，引导受害者在伪造网银界面输入账号与登录凭据，实时接管网银盗空账户资金。

## 2. 端侧用户诱导行为链（四步法）

1. 假买家在Marktplaats联系卖家称需1欧分验证身份 → 2. 经WhatsApp发送高仿Tikkie付款请求链接 → 3. 受害者点击后跳转至伪造网银登录界面输入账密 → 4. 攻击者实时窃取网银凭据并分批转空账户

## 3. 一手通报与诱骗话术原话

> Via die link denkt u dat u op de website van uw bank terechtkomt. Maar de link brengt u naar een nep-website.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击买家发来的所谓“1欧分验证”外部付款链接，始终仅在二手平台官方内置担保通道或自主打开的银行App内完成交易。

## 5. 一手核验信源

1. [Ik krijg een betaalverzoek voor 1 cent - Fraudehelpdesk](https://www.fraudehelpdesk.nl/fraude/ik-krijg-een-betaalverzoek-voor-1-cent/)
