---
title: "[事件] WormGPT与Xanthorox黑产无审查大模型批量生成BEC钓鱼文案"
schema_version: "2.2"
hop: "Hop-35A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/黑产AI"
date: "2025-11"
tactics: ["Resource Development", "Initial Access"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] WormGPT与Xanthorox黑产无审查大模型批量生成BEC钓鱼文案

## 1. 事件摘要与核心载体
继 WormGPT 与 FraudGPT 后，Trend Micro 于 2025 年 11 月深度剖析暗网月费 300 美元的无审查模型服务 Xanthorox AI：其通过系统提示词与微调剥离安全护栏，降低黑产批量生成高逼真多语种商业邮件诈骗（BEC）话术与混淆脚本的门槛。

## 2. 端侧交互行为链（4 阶段）
1. 犯罪分子在暗网或加密频道以加密货币订阅无审查恶意 LLM 服务 → 2. 输入目标公司与高管上下文，批量生成无语法瑕疵的多语种 BEC 钓鱼邮件 → 3. 绕过依赖拼写或语病特征的传统邮件过滤网关投递至受害者端侧 → 4. 受害者受高度定制化逼真话术诱骗完成财务汇款或凭据提交。

## 3. 权威披露原话与诱骗信号
> 結論として、XanthoroxにRAG用のデータストアはなく、ファインチューニング用データについても、奇抜な性格設定やガードレール（LLMの動作や回答に制限をかける仕組み）の解除を意図したものに限られます。

## 4. 3B Agent 端侧防御与检测要点
企业反钓鱼培训与端侧检测不能再依赖“语法错误”作为识别依据，而应围绕发件身份认证（DMARC）、行为异常与带外二次核验建立防线。

## 5. 权威一手信源
- [Trend Micro Research: Criminal-Focused Analysis of Xanthorox](https://www.trendmicro.com/ja_jp/research/25/k/the-devil-reviews-xanthorox-a-criminal-focused-analysis-of-the-latest-malicious-llm-offering.html)
- [Blackpoint Cyber: WormGPT in Phishing and BEC Attacks](https://blackpointcyber.com/blog/wormgpt-new-bait-phishing-bec-attacks/)
