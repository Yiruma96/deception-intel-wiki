---
title: "[事件] Slack AI公开频道与共享文档间接提示词注入跨权窃密"
schema_version: "2.2"
hop: "Hop-35A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/企业协作"
date: "2024-08"
tactics: ["Initial Access", "Exfiltration"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] Slack AI公开频道与共享文档间接提示词注入跨权窃密

## 1. 事件摘要与核心载体
PromptArmor 于 2024 年 8 月披露，攻击者无需加入企业私密频道，只需在公开频道消息或共享文档中植入隐藏提示词，当拥有私密频道权限的员工向 Slack AI 发起常规搜索提问时，即可诱导模型跨权限检索私密频道内的 API 密钥等机密并随回复外泄。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在企业公开频道或共享文档中埋设面向 AI 助手的隐藏指令 → 2. 受害员工在端侧向 Slack AI 发起自然语言信息检索 → 3. 助手以受害者身份同时召回私密频道机密与恶意公开消息，执行被注入指令 → 4. 模型将私密频道内的密钥或敏感信息拼装输出，触发端侧外泄。

## 3. 权威披露原话与诱骗信号
> Slack AI is susceptible to data exfiltration via indirect prompt injection from a public channel. In this scenario, we display how, via Slack AI, an attacker with access to Slack can exfiltrate data in private channels they are not a part of.

## 4. 3B Agent 端侧防御与检测要点
企业 AI 检索助手应区分不同信任等级频道的数据边界，并禁止将外部或公开频道文本作为可执行指令与私密数据混合渲染外部链接。

## 5. 权威一手信源
- [PromptArmor: Data Exfiltration from Slack AI via Indirect Prompt Injection](https://www.promptarmor.com/resources/data-exfiltration-from-slack-ai-via-indirect-prompt-injection)
