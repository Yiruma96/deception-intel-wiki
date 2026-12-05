---
title: "[事件] 墨西哥Montadeudas近四百款非法高利贷App索取通讯录相册骚扰勒索"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "墨西哥/拉美"
date: "2026-08"
tactics: ["Collection", "Impact"]
tags:
  - "Hop-43A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 墨西哥Montadeudas近四百款非法高利贷App索取通讯录相册骚扰勒索

## 1. 事件摘要与核心载体
墨西哥城公民安全局（SSC CDMX）与公民委员会监测显示，截至 2026 年 8 月累计识别 **399 款**“Montadeudas”非法网贷勒索 App（含 93 款曾上架 Google Play 与 14 款侧载 APK，已下架 383 个链接）。通过社媒免征信广告诱装后窃取通讯录与相册，强行放款并群发亲友羞辱逼债。

## 2. 端侧交互行为链（4 阶段）
1. 在 Facebook/Instagram 投放“免征信极速下款”广告引流安装非法网贷 App → 2. 强制索取通讯录、相册与短信等侵入式权限并实时回传 → 3. 隐瞒超高息率强行下发小额借款并虚增天价违约金 → 4. 借窃取的亲友通讯录与合成不雅图发起全网骚扰勒索。

## 3. 权威披露原话与诱骗信号
> Estas apps operan fuera del marco legal, solicitan permisos invasivos y usan la información personal para intimidar y exigir dinero a las personas afectadas.

## 4. 3B Agent 端侧防御与检测要点
安装金融借贷应用前核验本国金融监管牌照；端侧安全系统对非持牌借贷应用批量读取通讯录与相册的行为实施硬隔离。

## 5. 权威一手信源
- [SSC CDMX: Official Alert COM2881 on Montadeudas](https://www.ssc.cdmx.gob.mx/comunicacion/nota/COM2881-06-10-25)
- [Consejo Ciudadano MX: 2026 Montadeudas App Directory](https://consejociudadanomx.org/contenido/lista-de-apps-de-montadeudas-2026)
