---
title: "[事件] 巴西伪造央行Valores a Receber休眠资金查询网页诱填数据付PIX手续费"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "巴西"
date: "2024-03"
ui_self_check: "受害者在短信或社媒链接跳转的高仿巴西央行Valores a Receber待领资金查询网页与假WhatsApp客服界面中，被“名下有遗忘休眠资金待提取、需先付PIX释放税费”话术诱导，提交CPF身份信息并扫码支付假手续费。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 巴西伪造央行Valores a Receber休眠资金查询网页诱填数据付PIX手续费

## 0. §四.4 界面诱骗一句话自检
> 受害者在短信或社媒链接跳转的高仿巴西央行Valores a Receber待领资金查询网页与假WhatsApp客服界面中，被“名下有遗忘休眠资金待提取、需先付PIX释放税费”话术诱导，提交CPF身份信息并扫码支付假手续费。

## 1. 事件摘要与核心载体
巴西中央银行（BCB）发布专题反诈通报警示围绕官方“待领资金系统（Valores a Receber）”的规模化界面骗局：诈骗分子群发链接导流至高仿央行与 Gov.br 查询页，输入 CPF 后伪造一笔可观待领金额，诱导提交个人敏感资料并通过 PIX 支付所谓“释放费/手续费”或填写信用卡信息。

## 2. 端侧交互行为链（4 阶段）
1. 经短信、邮件与 WhatsApp 群发“央行休眠待领资金即将过期”查询链接 → 2. 高仿 Valores a Receber 网页诱导输入 CPF 税号并动态展示虚假可领余额 → 3. 弹出提现前置提示谎称需通过 PIX 缴纳跨行清算费或点击假客服链接核身 → 4. 骗取 PIX 转账资金并盗用受害者身份与银行卡数据。

## 3. 权威披露原话与界面诱骗信号
> O Banco Central não envia links nem entra em contato com ninguém para tratar sobre valores a receber ou para confirmar dados pessoais.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器严格校验巴西央行唯一官方查询域名 `valoresareceber.bcb.gov.br`，凡第三方域名展示休眠资金余额并生成收款 PIX 码的页面直接标红阻断。

## 5. 权威一手信源
- [Banco Central do Brasil: Golpes envolvendo Valores a Receber](https://www.bcb.gov.br/meubc/faqs/p/golpes-envolvendo-valores-a-receber)
