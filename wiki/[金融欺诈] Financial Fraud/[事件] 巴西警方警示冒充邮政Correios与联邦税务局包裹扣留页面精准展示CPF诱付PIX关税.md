---
title: "[事件] 巴西警方警示冒充邮政Correios与联邦税务局包裹扣留页面精准展示CPF诱付PIX关税"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "巴西"
date: "2025-08"
ui_self_check: "受害消费者在短信或WhatsApp打开的高仿巴西邮政Correios与海关包裹滞留查询网页界面，看到页面准确显示本人真实姓名、CPF税号与物流单号后信以为真，扫描页面生成的假PIX二维码支付“清关费”。"
tags:
  - "Hop-55A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 巴西警方警示冒充邮政Correios与联邦税务局包裹扣留页面精准展示CPF诱付PIX关税

## 0. §四.4 界面诱骗一句话自检
> 受害消费者在短信或WhatsApp打开的高仿巴西邮政Correios与海关包裹滞留查询网页界面，看到页面准确显示本人真实姓名、CPF税号与物流单号后信以为真，扫描页面生成的假PIX二维码支付“清关费”。

## 1. 事件摘要与核心载体
巴西里约热内卢民事警察等执法机构发布“网购扣留骗局（Golpe da Compra Retida）”警报：犯罪团伙结合泄露电商物流数据，冒充巴西邮政（Correios）、Mercado Livre 与联邦税务局发送包裹滞留海关通知，高仿查询网页精准回显收件人真实姓名、CPF 与运单号，诱导扫描页面动态生成的假 PIX 二维码缴纳清关放行税。

## 2. 端侧交互行为链（4 阶段）
1. 结合泄露网购物流数据向买家 WhatsApp/短信发送包裹被海关扣留通知 → 2. 点击进入高仿巴西邮政 Correios 追踪页面，界面精准展示买家真实姓名、CPF 与单号 → 3. 红字提示包裹需立即补缴进口清关费否则退回，并在页内生成 PIX 付款二维码 → 4. 消费者因个人数据真实而失去戒心，打开手机银行扫码完成不可逆 PIX 转账。

## 3. 权威披露原话与界面诱骗信号
> informando que uma encomenda foi retida “na Alfândega” ou “pela Receita Federal” e que é necessário pagar uma taxa... O pagamento é geralmente solicitado via Pix.

## 4. 3B Agent 端侧防御与检测要点
端侧提醒用户邮政官方查询绝不通过陌生外链直接生成个人/空壳公司名义收款的 PIX 码，拦截非 `correios.com.br` 域名渲染清关缴费二维码。

## 5. 权威一手信源
- [巴西里约州政府警务通报: Polícia Alerta para Novo Golpe da Compra Retida Correios PIX](https://www.rj.gov.br/radioroquettepinto/node/11307)
