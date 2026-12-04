---
title: "[事件] Storm-2657薪酬海盗借AiTM与假自助门户劫持高校员工工资卡"
schema_version: "2.2"
hop: "Hop-36A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国/加拿大"
date: "2025-10"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] Storm-2657薪酬海盗借AiTM与假自助门户劫持高校员工工资卡

## 1. 事件摘要与核心载体
微软威胁情报于 2025 年 10 月与 2026 年 4 月连续披露 Storm-2657 与 Storm-2755“薪酬海盗（Payroll Pirate）”行动，FBI IC3 亦发布预警：攻击者通过钓鱼邮件或恶意搜索广告诱导高校与企业员工登录仿冒 Workday/薪酬自助门户，借 AiTM 劫持会话并篡改工资直存银行账户截留薪资。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼邮件或搜索引擎恶意广告诱导员工访问高仿 HR/薪酬自助门户 → 2. 利用中间人代理（AiTM）实时窃取账号凭证与 MFA 会话 Cookie → 3. 登录员工真实 HR 档案将工资直存账号改为攻击者控制银行卡（并配置邮箱规则隐藏通知） → 4. 发薪日自动将员工工资划转盗走。

## 3. 权威披露原话与诱骗信号
> Microsoft Threat Intelligence has observed a financially motivated threat actor that we track as Storm-2657 compromising employee accounts to gain unauthorized access to employee profiles and divert salary payments to attacker-controlled accounts.

## 4. 3B Agent 端侧防御与检测要点
HR 与薪酬 SaaS 平台必须部署抗钓鱼 MFA（FIDO2），并在修改工资收款账户时触发短信/管理端强制冷却期与人工复核。

## 5. 权威一手信源
- [Microsoft Security Blog: Investigating Targeted 'Payroll Pirate' Attacks (Storm-2657)](https://www.microsoft.com/en-us/security/blog/2025/10/09/investigating-targeted-payroll-pirate-attacks-affecting-us-universities/)
- [FBI IC3 PSA250424: Cyber Criminals Impersonating Employee Self-Service Websites](https://www.ic3.gov/PSA/2025/PSA250424)
