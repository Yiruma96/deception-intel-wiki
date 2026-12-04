---
title: "[APT] Charming Kitten APT35 假冒记者智库长周期养号与MFA凭证劫持"
schema_version: "2.2"
hop: "Hop-32B"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "中东/欧美"
date: "2024-08"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] Charming Kitten APT35 假冒记者智库长周期养号与MFA凭证劫持

## 1. 事件摘要与核心载体
Charming Kitten（APT35 / Mint Sandstorm）长期假冒知名媒体记者与智库学者身份，经邮件与即时通讯多轮建立信任后投递高仿登录页，实时中继劫持账号密码与多因素验证码（MFA），并使用 HYPERSCRAPE 工具批量导出受害者邮箱。

## 2. 端侧交互行为链（4 阶段）
1. 冒充知名媒体或智库专家发起学术访谈或审稿邀约，多轮寒暄建立信任 → 2. 引导目标切换至加密聊天或打开“加密稿件/会议文档”链接 → 3. 在高仿邮箱登录页实时截获账密与一次性 MFA 验证码 → 4. 登录邮箱批量导出历史邮件与通讯录用于二次钓鱼。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字邮件对话原文（核心套路为冒充资深记者/学者邀请审阅文章或参会）。

## 4. 3B Agent 端侧防御与检测要点
对高价值目标强制启用硬件安全密钥（FIDO2/WebAuthn）；3B Agent 对陌生“媒体/智库”来信中要求再次输入邮箱账密与 MFA 的外部跳转页面立即预警。

## 5. 权威一手信源
- [Check Point: Educated Manticore (APT35) Spear-Phishing Campaign](https://blog.checkpoint.com/security/educated-manticore-reemerges-iranian-spear-phishing-campaign-targeting-high-profile-figures/)
