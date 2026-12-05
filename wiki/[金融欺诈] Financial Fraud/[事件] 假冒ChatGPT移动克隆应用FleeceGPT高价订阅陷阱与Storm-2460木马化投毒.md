---
title: "[事件] 假冒ChatGPT移动克隆应用FleeceGPT高价订阅陷阱与Storm-2460木马化投毒"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-45B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/iOS与Android"
date: "2025-08"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-45B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假冒ChatGPT移动克隆应用FleeceGPT高价订阅陷阱与Storm-2460木马化投毒

## 1. 事件摘要与核心载体
Sophos 与 CERT-EU（引述微软 2025 年 8 月报告）披露两类假 ChatGPT 威胁：一是双商店大量卡在合规边缘的 FleeceGPT 克隆应用，借铺天盖地广告逼迫用户签约高额隐蔽周/月订阅；二是 Storm-2460 借木马化 ChatGPT 应用捆绑 PipeMagic 后门并结合 CVE-2025-29824 零日提权勒索。

## 2. 端侧交互行为链（4 阶段）
1. 在应用商店仿冒 ChatGPT 名称图标刷榜，或搭建假桌面端下载页 → 2. 移动端以全屏广告与试用限制诱导开通高价自动续费订阅；桌面端诱骗运行木马化安装包 → 3. 持续隐蔽扣费收割，或后台释放 PipeMagic 后门结合零日漏洞提权 → 4. 造成长期订阅失血或企业勒索入侵。

## 3. 权威披露原话与诱骗信号
> Fleeceware apps are specifically designed to stay on the edge of what's allowed by Google and Apple in terms of service

## 4. 3B Agent 端侧防御与检测要点
下载主流 AI 应用务必核验官方认证开发者名称（如 OpenAI），警惕首启即强制绑卡开启高价周订阅的克隆套壳应用。

## 5. 权威一手信源
- [Sophos: Fake ChatGPT Fleeceware Apps Report](https://www.sophos.com/en-us/press/press-releases/2023/05/fake-chatgpt-apps-scam-sophos-reports)
- [CERT-EU: Storm-2460 Trojanized ChatGPT & PipeMagic (CB25-09)](https://cert.europa.eu/publications/threat-intelligence/cb25-09/)
