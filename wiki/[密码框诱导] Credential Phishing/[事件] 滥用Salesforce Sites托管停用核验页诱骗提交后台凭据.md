---
title: "[事件] 滥用Salesforce Sites托管停用核验页诱骗提交后台凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "英国/欧洲"
date: "2026-02"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 滥用Salesforce Sites托管停用核验页诱骗提交后台凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在托管于真实Salesforce Sites域名的仿冒组织登录核验页上，被“组织因订阅过期或计费冻结已临时停用”话术诱导输入现有用户名与密码，导致CRM后台凭据失窃。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：英国/欧洲 ｜ **时间**：`2026-02`
- **核心摘要**：攻击者借第三方计费平台合法邮件冒充Salesforce发送组织停用告警，将受害者引至托管在Salesforce Sites的仿冒登录核验页，诱使输入后台账密恢复权限。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者借用第三方订阅计费平台的生产邮件系统发送带合法DKIM签名的“Salesforce@”告警邮件 → 2. 邮件谎称收件人的Salesforce组织因账单冻结或订阅到期被临时停用 → 3. 受害者点击恢复链接进入托管在合法Salesforce Sites子域上的高仿登录核验页 → 4. 页面诱导营销与客服人员输入原有CRM用户名和密码以解除停用，凭据被攻击者窃取

## 3. 一手通报与诱骗话术原话

> The pretext was mundane: the recipient's Salesforce organization had been temporarily deactivated, blamed on a trial or subscription expiry, prolonged inactivity, or a billing hold. Simply sign in with your existing username and password.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

核实CRM账号停用通知时应通过书签手动访问企业专属Salesforce实例，警惕托管在公共Sites子域上的登录表单。

## 5. 一手核验信源

1. [Salesforce Sites Phishing: The Attacker Owned Nothing - Ironscales](https://ironscales.com/threat-intelligence/salesforce-sites-phishing-attacker-owned-nothing)
