---
title: "[事件] LLMjacking盗取云端大模型API密钥与仿冒Claude ChatGPT钓鱼算力套现"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/云与AI开发者"
date: "2026-06"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-40A"
  - "RealWorldCase"
---

# [事件] LLMjacking盗取云端大模型API密钥与仿冒Claude ChatGPT钓鱼算力套现

## 1. 事件摘要与核心载体
Sysdig 首度命名 LLMjacking（测算多区域跑满配额单日损失可超 4.6 万美元），DoiT 2026 年实测受害企业云账单两天飙升至 52.2 万美元；ANY.RUN 监测 2026 年 4–10 月爆发 1,258 起仿冒 Claude/ChatGPT/Codex 钓鱼活动，窃取开发者账号与 API Key 后注入黑产反向代理池转卖算力。

## 2. 端侧交互行为链（4 阶段）
1. 发送仿冒官方“免费升级 Claude Max”或异常告警邮件诱骗登录或 OAuth 授权，或经窃密木马盗取云端 API Key → 2. 自动化探测凭证在 OpenAI/Anthropic/AWS Bedrock 上的模型调用配额 → 3. 将受害者密钥接入黑产大模型反向代理池低价兜售无限算力 → 4. 直至天价云账单警报触发方被企业察觉。

## 3. 权威披露原话与诱骗信号
> Considering the worst-case scenario where an attacker abuses Anthropic Claude 2.x and reaches the quota limit in multiple regions, the cost to the victim can be over $46,000 per day.

## 4. 3B Agent 端侧防御与检测要点
为大模型 API 密钥配置严格每日消费上限与 IP 白名单，杜绝将密钥硬编码进仓库，并对仿冒 AI 品牌免费会员升级的钓鱼域名实施端侧阻断。

## 5. 权威一手信源
- [Sysdig: LLMjacking - Stolen Cloud Credentials Used in New AI Attack](https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack)
- [DoiT: LLMjacking - When Attackers Run Claude on Your AWS Bill](https://www.doit.com/blog/llmjacking-when-attackers-run-claude-on-your-aws-bill)
