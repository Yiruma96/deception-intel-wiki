---
title: "[事件] EchoLeak微软365 Copilot零点击间接提示词注入数据越权外泄"
schema_version: "2.2"
hop: "Hop-35A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/企业云办公"
date: "2025-06"
tactics: ["Initial Access", "Exfiltration"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] EchoLeak微软365 Copilot零点击间接提示词注入数据越权外泄

## 1. 事件摘要与核心载体
Aim Security 发现并于 2025 年 6 月披露的 EchoLeak（CVE-2025-32711，微软已于 2025 年 5 月完成服务端修复）是针对 Microsoft 365 Copilot 的零点击间接提示词注入漏洞。外部未授权邮件中的隐藏指令在 RAG 检索时与企业内部敏感上下文混处同一推理窗口，导致模型越权外泄机密信息。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向目标企业邮箱发送包含隐藏指令的外部邮件，无需用户点击 → 2. 受害者日常向 Copilot 提问时，RAG 引擎自动召回该邮件与内部机密文档 → 3. 模型混淆外部不可信指令与用户真实意图，触发上下文越权提取敏感内容 → 4. 按隐藏指令静默外传企业机密，终端无明显异常提示。

## 3. 权威披露原话与诱骗信号
> Ai command injection in M365 Copilot allows an unauthorized attacker to disclose information over a network.

## 4. 3B Agent 端侧防御与检测要点
在企业 AI 助手架构中严格隔离外部不可信数据源与内部机密检索上下文，并对模型输出中的所有外部链接与自动加载请求实施严格白名单过滤。

## 5. 权威一手信源
- [CVE-2025-32711 Official Record](https://www.cve.org/CVERecord?id=CVE-2025-32711)
- [NVD: CVE-2025-32711](https://nvd.nist.gov/vuln/detail/cve-2025-32711)
- [Trend Micro Research: Insights from EchoLeak](https://www.trendmicro.com/ja_jp/research/25/g/preventing-zero-click-ai-threats-insights-from-echoleak.html)
