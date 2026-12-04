---
title: "[事件] UNC6040假冒IT支持语音钓鱼诱连Salesforce Data Loader盗库勒索"
schema_version: "2.2"
hop: "Hop-36A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球企业"
date: "2025-06"
tactics: ["Initial Access", "Exfiltration"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] UNC6040假冒IT支持语音钓鱼诱连Salesforce Data Loader盗库勒索

## 1. 事件摘要与核心载体
Google GTIG 于 2025 年 6 月及 8 月披露，以经济利益为导向的威胁集群 UNC6040 冒充企业 IT 支持发起语音钓鱼（Vishing），诱骗员工访问钓鱼面板并授权连接恶意 Salesforce Data Loader 应用，随即自动化批量导出企业客户数据库并由关联勒索团伙索要比特币。

## 2. 端侧交互行为链（4 阶段）
1. 冒充公司内部 IT 服务台致电目标员工谎称需处理账号安全或应用配置 → 2. 诱导员工访问高仿 Okta 登录页套取凭证与多因素验证码 → 3. 电话口头引导在 Salesforce 中授权连接恶意修改版 Data Loader 应用 → 4. 立即批量导出企业核心客户库并在数月后发起数据公开勒索。

## 3. 权威披露原话与诱骗信号
> UNC6040 is a financially motivated threat cluster that accesses victim networks by voice phishing social engineering. Upon obtaining access, UNC6040 has been observed immediately exfiltrating data from the victim's Salesforce environment using Salesforce's Data Loader application.

## 4. 3B Agent 端侧防御与检测要点
在企业 SaaS 租户中严格收紧连接应用（Connected Apps）审批白名单并限制普通员工使用 Data Loader 批量导出权限；IT 支持核验须走内部工单带外确认。

## 5. 权威一手信源
- [Google Cloud GTIG: From Voice Phishing to Data Extortion (UNC6040)](https://cloud.google.com/blog/topics/threat-intelligence/voice-phishing-data-extortion)
