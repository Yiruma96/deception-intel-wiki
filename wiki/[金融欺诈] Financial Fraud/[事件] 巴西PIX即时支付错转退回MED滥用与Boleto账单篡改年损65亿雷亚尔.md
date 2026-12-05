---
title: "[事件] 巴西PIX即时支付错转退回MED滥用与Boleto账单篡改年损65亿雷亚尔"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "巴西"
date: "2026-03"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-43A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 巴西PIX即时支付错转退回MED滥用与Boleto账单篡改年损65亿雷亚尔

## 1. 事件摘要与核心载体
巴西银行联合会（Febraban）与巴西央行报告显示，2024 年巴西 PIX 即时支付欺诈高达 65 亿雷亚尔（同比增 80%），2025 年争议退回机制（MED）追回率仅 9.3%。骗子故意错转 PIX 并催促退回至第三方账号，随即再向银行发起 MED 撤回实现双重套现，并叠加篡改 Boleto 付款码诈骗。

## 2. 端侧交互行为链（4 阶段）
1. 骗子向受害者错转一笔 PIX 款项或发送篡改收款条码的假 Boleto 账单 → 2. 立即经 WhatsApp 或电话焦急催促将错转款退回 → 3. 诱导受害者不使用银行官方“原路退回”功能，而是单独转账至骗子指定的第三方 PIX 密钥 → 4. 随后对原交易发起 MED 争议撤回，实现资金双重收割。

## 3. 权威披露原话与诱骗信号
> Ao receber pedido de estorno de um Pix enviado erroneamente, cliente deve usar as ferramentas dentro do aplicativo de seu banco.

## 4. 3B Agent 端侧防御与检测要点
收到陌生 PIX 错转款项务必仅使用银行 App 内置“原路退回（Devolver）”按钮，绝不向对方提供的其他账号另行转账。

## 5. 权威一手信源
- [Febraban: PIX Wrong Transfer & MED Fraud Alert](https://portal.febraban.org.br/noticia/4165/pt-br)
- [Central Bank of Brazil: Pix Management Report 2026 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/relatorio_de_gestao_pix/relatorio_gestao_pix_2026.pdf)
