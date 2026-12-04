---
title: "[事件] 北美假冒E-ZPass高速过路费欠缴短信钓鱼跨州爆发预警"
schema_version: "2.2"
hop: "Hop-36B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国/跨州"
date: "2025-01"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-36B"
  - "RealWorldCase"
---

# [事件] 北美假冒E-ZPass高速过路费欠缴短信钓鱼跨州爆发预警

## 1. 事件摘要与核心载体
FBI IC3（PSA240412）与 FTC 2024–2025 年连续发布紧急预警，北美多州爆发假冒 E-ZPass、SunPass、FasTrak 等高速收费机构的欠费短信钓鱼，仅初期数周即接报逾 2,000 起投诉。短信以 $12.51 小额欠费与 $50 高额滞纳金恐吓诱导跳转仿冒域名，窃取银行卡与驾照信息。

## 2. 端侧交互行为链（4 阶段）
1. 随机向全美手机号群发欠缴小额高速过路费并威胁高额滞纳金的短信 → 2. 诱导点击拼写近似官方州收费机构的钓鱼域名链接 → 3. 要求输入信用卡、银行账户及驾照号码以“立即结清欠款” → 4. 盗刷受害者卡片并利用驾照等身份信息实施身份盗窃。

## 3. 权威披露原话与诱骗信号
> (State Toll Service Name): We've noticed an outstanding toll amount of $12.51 on your record. To avoid a late fee of $50.00, visit https://myturnpiketollservices.com to settle your balance.

## 4. 3B Agent 端侧防御与检测要点
核查高速通行费请直接登录官方收费机构 App 或官网，切勿点击短信陌生链接；3B Agent 识别“欠缴通行费 + 滞纳金倒计时 + 非官方域名”短信模板并自动拦截。

## 5. 权威一手信源
- [FBI IC3 PSA240412: Smishing Scam Regarding Road Toll Services](https://www.ic3.gov/PSA/2024/PSA240412)
- [FTC: Got a Text About Unpaid Tolls? It's Probably a Scam](https://consumer.ftc.gov/consumer-alerts/2025/01/got-text-about-unpaid-tolls-its-probably-scam)
