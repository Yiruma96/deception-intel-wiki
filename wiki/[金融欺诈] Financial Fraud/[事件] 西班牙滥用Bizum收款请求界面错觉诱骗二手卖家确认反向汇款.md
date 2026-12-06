---
title: "[事件] 西班牙滥用Bizum收款请求界面错觉诱骗二手卖家确认反向汇款"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61A"
region: "西班牙"
date: "2021-12"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 西班牙滥用Bizum收款请求界面错觉诱骗二手卖家确认反向汇款

## 0. §四.4 界面诱骗一句话自检

> 二手卖家在西班牙银行App的Bizum收款请求确认弹窗中，被假买家“即时付款”话术与相似界面错觉诱导点击接受并验证，实为向骗子反向汇款。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：西班牙 ｜ **时间**：`2021-12`
- **核心摘要**：诈骗者假冒二手交易平台买家并主动提出用西班牙即时支付Bizum付款，实则向卖家发起“收款请求（Solicitud de dinero）”，利用卖家期待入账的心理与相似弹窗界面诱骗点击确认，实为向骗子即时汇款。

## 2. 端侧用户诱导行为链（四步法）

1. 假买家在二手平台联系卖家约定通过Bizum即时付款 → 2. 攻击者反向发送同等金额的Bizum“Solicitud de dinero”请求 → 3. 卖家误将扣款弹窗当成收款确认点击接受并验证 → 4. 资金经Bizum不可逆即时转入假买家账户

## 3. 一手通报与诱骗话术原话

> En realidad, en vez de realizar el pago enviará una solicitud de dinero al vendedor, el cual en caso de aceptar estará pagando la cuantía a su supuesto comprador.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

使用Bizum收款无需手动点击“接受”或确认弹窗，确认前务必逐字核对界面提示是收款入账还是付款请求。

## 5. 一手核验信源

1. [Detectada nueva estrategia de estafa a través de Bizum solicitando dinero en vez de enviarlo - INCIBE](https://www.incibe.es/ciudadania/avisos/detectada-nueva-estrategia-de-estafa-traves-de-bizum-solicitando-dinero-en)
