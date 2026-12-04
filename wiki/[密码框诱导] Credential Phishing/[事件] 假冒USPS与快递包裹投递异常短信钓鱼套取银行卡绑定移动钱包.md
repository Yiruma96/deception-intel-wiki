---
title: "[事件] 假冒USPS与快递包裹投递异常短信钓鱼套取银行卡绑定移动钱包"
schema_version: "2.2"
hop: "Hop-36B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国/欧美"
date: "2025-04"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-36B"
  - "RealWorldCase"
---

# [事件] 假冒USPS与快递包裹投递异常短信钓鱼套取银行卡绑定移动钱包

## 1. 事件摘要与核心载体
FTC 2025 年 4 月数据披露，2024 年全美短信诈骗总损失达 4.7 亿美元（为 2020 年的 5 倍），其中假包裹投递问题高居申报量首位；USPIS 于 2025 年 5 月再次预警。攻击者群发包裹地址不全短信诱导支付小额重派费，实则套取完整信用卡号、CVV 与银行 OTP 并绑定至犯罪分子移动钱包盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 经 SMS/iMessage 群发包裹地址缺失或滞留通知（常诱导回复 Y 激活外链） → 2. 跳转高仿快递官网要求核对住址并支付 $0.30–$3 小额重派费 → 3. 窃取信用卡号、有效期、CVV 及身份信息，进一步套取银行短信验证码 → 4. 将受害者卡片绑定至攻击者控制的 Apple Pay/Google Wallet 实施异地盗刷。

## 3. 权威披露原话与诱骗信号
> 官方通告概括其核心特征为未订阅追踪却收到含陌生链接的包裹异常短信，并以小额重派费诱骗输入卡号与身份信息（未披露单条逐字短信原文）。

## 4. 3B Agent 端侧防御与检测要点
快递承运商绝不会通过陌生链接索要信用卡号支付小额重派费；端侧短信过滤模型结合“未知快递短链 + 信用卡与 OTP 输入页”实施双重拦截。

## 5. 权威一手信源
- [USPIS: Smishing - Package Tracking Text Scams](https://www.uspis.gov/news/scam-article/smishing-package-tracking-text-scams)
- [FTC: Overall Losses to Text Scams Hit $470 Million](https://www.ftc.gov/news-events/news/press-releases/2025/04/new-ftc-data-show-top-text-message-scams-2024-overall-losses-text-scams-hit-470-million)
