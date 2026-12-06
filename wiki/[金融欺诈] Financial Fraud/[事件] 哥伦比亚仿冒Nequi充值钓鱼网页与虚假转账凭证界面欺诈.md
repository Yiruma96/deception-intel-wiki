---
title: "[事件] 哥伦比亚仿冒Nequi充值钓鱼网页与虚假转账凭证界面欺诈"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-64A"
region: "哥伦比亚"
date: "2024-05"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 哥伦比亚仿冒Nequi充值钓鱼网页与虚假转账凭证界面欺诈

## 0. §四.4 界面诱骗一句话自检

> 受害者在搜索引擎引流的高仿Nequi充值网页或面对伪造Nequi转账成功界面时，被快速充值与已付款催发货话术诱导泄露账户凭据或放货受损。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：哥伦比亚 ｜ **时间**：`2024-05`
- **核心摘要**：哥伦比亚国家警察CSIRT-PONAL通报，不法分子通过搜索引擎投毒将Nequi充值用户引流至仿冒网页窃取钱包凭据，同时衍生虚假Nequi转账凭证界面在交易中诱导商户盲目放货。

## 2. 端侧用户诱导行为链（四步法）

1. 诈骗者投放仿冒Nequi充值搜索结果或使用假凭证生成器伪造转账界面 → 2. 受害者误入高仿Nequi充值页或查看对方展示的虚假付款成功截图 → 3. 页面套取钱包登录凭据或骗子以到账延迟施压催促立即交货 → 4. 导致Nequi钱包资金被盗转或商户在未实收款项下蒙受货损

## 3. 一手通报与诱骗话术原话

> Si acostumbra a realizar la recarga de su billetera digital NEQUI, este muy atento al link de acceso que obtiene en el buscador web.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿通过搜索引擎广告链接登录或充值Nequi，收款时务必在官方Nequi应用内扫描凭证二维码并核对真实余额变动。

## 5. 一手核验信源

1. [Boletín Informativo No. 009 - Alerta Posible Estafa de recargas cuentas NEQUI (CSIRT-PONAL)](https://cc-csirt.policia.gov.co/alertas-tips/2024/i-trimestre/boletin-informativo-no-009-alerta-posible-estafa-d)
2. [¿Cómo saber si un pago hecho desde Nequi es real? (Nequi)](https://ayuda.nequi.com.co/hc/es/articles/34035891603341--C%C3%B3mo-saber-si-un-pago-hecho-desde-Nequi-es-real)
