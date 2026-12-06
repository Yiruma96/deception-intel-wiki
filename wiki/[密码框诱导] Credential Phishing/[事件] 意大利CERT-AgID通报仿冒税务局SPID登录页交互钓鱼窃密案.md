---
title: "[事件] 意大利CERT-AgID通报仿冒税务局SPID登录页交互钓鱼窃密案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-68A"
region: "意大利"
date: "2026-11"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 意大利CERT-AgID通报仿冒税务局SPID登录页交互钓鱼窃密案

## 0. §四.4 界面诱骗一句话自检

> 受害者在高度仿冒意大利税务局Agenzia delle Entrate与SPID国家数字身份登录网页界面，被查阅税务补贴通知的话术诱导输入数字身份密码及动态核验凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：意大利 ｜ **时间**：`2026-11`
- **核心摘要**：意大利CERT-AgID披露假冒税务局Agenzia delle Entrate的交互式钓鱼，架设高仿SPID数字身份登录页并实时弹窗索取密码、网银信息与多因素验证码。

## 2. 端侧用户诱导行为链（四步法）

1. 发送伪造意大利税务局Agenzia delle Entrate补贴或专有区通知邮件 → 2. 链接跳转至复刻AgID标识的高仿SPID与CIE国家数字身份登录界面 → 3. 预填邮箱诱导受害者输入数字身份密码并由攻击者通过Telegram面板实时接管会话 → 4. 动态下发伪造短信、App核验及自定义问答弹窗窃取多因素认证凭据

## 3. 一手通报与诱骗话术原话

> La pagina web fraudolenta presenta agli utenti una falsa schermata di accesso all'area riservata dell'Agenzia delle Entrate che simula il vero modulo di login tramite SPID, riportando anche il logo di AgID.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器应校验SPID与CIE官方身份提供商受信任域名白名单，拦截驻留在被黑第三方站点上的交互式数字身份密码与OTP采集框。

## 5. 一手核验信源

1. [Agenzia delle Entrate – campagna di phishing mirata alle Pubbliche Amministrazioni - CERT-AGID](https://cert-agid.gov.it/news/agenzia-delle-entrate-campagna-di-phishing-mirata-alle-pubbliche-amministrazioni/)
2. [L'identità digitale CIE nel mirino dei criminali con phishing interattivo - CERT-AGID](https://cert-agid.gov.it/news/lidentita-digitale-cie-nel-mirino-dei-criminali-con-phishing-interattivo/)
