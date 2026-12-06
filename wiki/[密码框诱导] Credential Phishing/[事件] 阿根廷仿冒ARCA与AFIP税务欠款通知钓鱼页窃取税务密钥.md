---
title: "[事件] 阿根廷仿冒ARCA与AFIP税务欠款通知钓鱼页窃取税务密钥"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "阿根廷"
date: "2026-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 阿根廷仿冒ARCA与AFIP税务欠款通知钓鱼页窃取税务密钥

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿阿根廷ARCA与原AFIP的虚假税务登录网页，被稽查欠税须立即处理的话术诱导输入CUIT税号、税务密钥及支付信息。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：阿根廷 ｜ **时间**：`2026-03`
- **核心摘要**：诈骗者盗用阿根廷税务与海关总署ARCA及原AFIP标识群发假邮件与社媒消息，谎称稽查欠税诱导受害者点击钓鱼链接进入仿冒登录页，套取个人Clave Fiscal税务密钥与付款资料。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充ARCA或原AFIP通过邮件与社媒发送虚假税务稽查欠款通知 → 2. 诱导点击内嵌钓鱼链接进入高仿税务申报登录网页 → 3. 页面以冻结账户或司法追责施压要求验证身份并补缴税款 → 4. 诱骗受害者提交CUIT与Clave Fiscal税务密钥导致账户失窃

## 3. 一手通报与诱骗话术原话

> ARCA nunca solicita pagos ni datos personales por mail; los correos electrónicos que envía ARCA solamente son para notificar al contribuyente que tiene una comunicación oficial en su Domicilio Fiscal Electrónico.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击涉税邮件中的外部链接，务必直接访问arca.gob.ar并在电子税务信箱中独立核对通知，同时将可疑邮件转发至官方举报邮箱。

## 5. 一手核验信源

1. [Tres formas simples para detectar una estafa en nombre de ARCA](https://servicioscf.afip.gob.ar/publico/sitio/contenido/novedad/ver.aspx?id=4410)
2. [Alerta: estafas por correo electrónico - AFIP - ARCA](https://servicioscf.afip.gob.ar/publico/sitio/contenido/novedad/ver.aspx?id=4671)
