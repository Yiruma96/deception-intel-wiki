---
title: "[事件] 巴西仿冒Receita Federal清关网页诱导Pix扫码付款"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-64A"
region: "巴西"
date: "2026-04"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 巴西仿冒Receita Federal清关网页诱导Pix扫码付款

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿巴西联邦税务局清关缴费网页，被国际包裹扣留须缴税的话术诱导点击Pix二维码并向涉诈账户扫码转账。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：巴西 ｜ **时间**：`2026-04`
- **核心摘要**：诈骗团伙冒充巴西联邦税务局发送含真实姓名与CPF的清关催缴短信，引导受害者进入高仿缴费网页，利用包裹退运恐吓诱导其通过页面Pix二维码或银行卡支付虚假税费。

## 2. 端侧用户诱导行为链（四步法）

1. 短信冒充Receita Federal推送含个人CPF信息的包裹清关缴费链接 → 2. 点击跳转高仿巴西联邦税务局与物流追踪缴费网页 → 3. 页面以扣留包裹和信用违约施压要求立即缴税 → 4. 诱导受害者在页面扫描涉诈Pix二维码或填卡完成扣款

## 3. 一手通报与诱骗话术原话

> A Receita Federal nunca liga ou envia mensagens para cobrar pagamentos de liberação de encomendas. Não faça pagamentos por links, Pix, QR Code ou cartões apresentados nessas mensagens.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击短信中的清关缴费链接或扫描不明Pix码，务必直接登录官方Gov.br门户或物流官方App核验包裹税费。

## 5. 一手核验信源

1. [É Golpe? — Receita Federal - GOV.BR](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/e-golpe)
