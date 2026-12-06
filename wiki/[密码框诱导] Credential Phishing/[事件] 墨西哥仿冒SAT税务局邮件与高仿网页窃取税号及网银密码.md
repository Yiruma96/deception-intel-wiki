---
title: "[事件] 墨西哥仿冒SAT税务局邮件与高仿网页窃取税号及网银密码"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "墨西哥"
date: "2026-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 墨西哥仿冒SAT税务局邮件与高仿网页窃取税号及网银密码

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿墨西哥SAT税务局及关联银行的虚假网页界面，被税务核验或退税更新话术诱导输入个人税号、登录密码与银行凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：墨西哥 ｜ **时间**：`2026-06`
- **核心摘要**：不法分子伪造墨西哥税务管理局SAT标识与发件地址群发钓鱼邮件，诱导纳税人点击链接进入高仿SAT及银行门户网页，借核验或退税名义窃取个人密钥、密码并投递恶意程序。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充SAT与财政部发送伪造税务核验或银行联动钓鱼邮件 → 2. 诱导点击邮件链接访问高仿SAT门户或假银行网页 → 3. 页面弹窗要求输入纳税人密钥、登录密码或下载所谓税务软件 → 4. 窃取受害者税务与网银凭据实施账户接管与资金盗刷

## 3. 一手通报与诱骗话术原话

> En el SAT no distribuimos software, ni solicitamos ejecutar, guardar o descargar archivos, ni requerimos información personal, claves o contraseñas, ni tampoco mandamos enlaces o vínculos por correo.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅通过手动输入sat.gob.mx或gob.mx/sat访问官方门户，切勿点击可疑税务邮件链接或下载运行附件程序。

## 5. 一手核验信源

1. [Correos falsos identificados | Servicio de Administración Tributaria (SAT)](https://www.gob.mx/sat/acciones-y-programas/correos-falsos-identificados)
