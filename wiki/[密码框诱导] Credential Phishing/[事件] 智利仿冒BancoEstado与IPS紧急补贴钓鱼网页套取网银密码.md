---
title: "[事件] 智利仿冒BancoEstado与IPS紧急补贴钓鱼网页套取网银密码"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "智利"
date: "2026-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 智利仿冒BancoEstado与IPS紧急补贴钓鱼网页套取网银密码

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿智利社会保障局IPS与BancoEstado的虚假补贴申领网页，被紧急政府补贴待领取的话术诱导输入个人身份信息与银行登录密码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：智利 ｜ **时间**：`2026-05`
- **核心摘要**：诈骗团伙借智利灾害或民生补贴发放时机，冒充IPS ChileAtiende与BancoEstado发送短信及邮件，诱导受害者点击链接进入高仿申领网页，填报银行账号与密码实施盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充IPS ChileAtiende或BancoEstado发送紧急补贴已获批短信与邮件 → 2. 诱导点击链接跳转高仿政府补贴验证与银行登录网页 → 3. 页面以补贴即将冻结或过期施压要求立即核验银行账户 → 4. 受害者在钓鱼密码框输入网银账号与密码导致账户被盗刷

## 3. 一手通报与诱骗话术原话

> Ni el IPS ChileAtiende, ni BancoEstado te enviarán correos o mensajes con vínculos que debas abrir para ingresar datos personales o bancarios.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿打开短信或邮件中声称领取补贴的链接，务必直接访问chileatiende.cl或银行官方App核实补贴资格且绝不透露网银密码。

## 5. 一手核验信源

1. [Más Vale Prevenir - IPS ChileAtiende](https://www.ips.gob.cl/mas-vale-prevenir)
2. [Actualización ANCI: filtraciones por robo de credenciales](https://anci.gob.cl/noticias/actualizacion-anci-filtraciones-por-robo-de-credenciales/)
