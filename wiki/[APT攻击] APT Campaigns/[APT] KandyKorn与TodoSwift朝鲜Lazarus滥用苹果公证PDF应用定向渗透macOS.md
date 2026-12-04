---
title: "[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-37B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/加密交易所"
date: "2024-08"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-37B"
  - "APT"
---

# [APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS

## 1. 事件摘要与核心载体
Elastic、SentinelOne 与 Objective-See 披露朝鲜 Lazarus 组织针对加密交易所工程师投递 KandyKorn 与 TodoSwift：利用 Discord 套利机器人诱饵及经苹果合法签名公证的 Swift/PDF 阅读器应用绕过 Gatekeeper，前台展示正常诱饵 PDF 掩护后台纯内存反射加载后门。

## 2. 端侧交互行为链（4 阶段）
1. 在 Discord 私信推送套利机器人压缩包或行业研究 PDF 诱饵应用 → 2. 借苹果合法公证签名绕过 Gatekeeper 安全警告顺利启动 → 3. 前台打开正常比特币行业 PDF 报告麻痹受害者 → 4. 后台经纯内存反射加载部署远控后门窃取交易所核心资产与凭证。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中摘录逐字对话原话（核心对抗机制为滥用合法 Apple Notarization 签名与纯内存加载）。

## 4. 3B Agent 端侧防御与检测要点
即使通过苹果公证的未知来源 PDF 阅读器应用亦不可轻信；端侧监控陌生文档阅读应用发起异常外联及纯内存反射模块加载行为。

## 5. 权威一手信源
- [Elastic Security Labs: DPRK Passing Out KandyKorn](https://www.elastic.co/security-labs/threat-command/elastic-catches-dprk-passing-out-kandykorn)
- [Objective-See: Mac Malware of 2024 (PDF)](https://objective-see.org/downloads/MacMalware_2024.pdf)
