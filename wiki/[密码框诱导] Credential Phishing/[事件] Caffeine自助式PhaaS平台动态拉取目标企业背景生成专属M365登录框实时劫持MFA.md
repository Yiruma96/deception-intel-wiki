---
title: "[事件] Caffeine自助式PhaaS平台动态拉取目标企业背景生成专属M365登录框实时劫持MFA"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球企业M365租户（含中俄欧美模板）"
date: "2024-06"
ui_self_check: "企业员工在动态加载本公司专属Logo与背景图的高仿Microsoft 365单点登录网页界面，被“会话超时或查看加密业务单据需重验身份”话术诱导连续输入企业邮箱账密与实时MFA令牌。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Caffeine自助式PhaaS平台动态拉取目标企业背景生成专属M365登录框实时劫持MFA

## 0. §四.4 界面诱骗一句话自检
> 企业员工在动态加载本公司专属Logo与背景图的高仿Microsoft 365单点登录网页界面，被“会话超时或查看加密业务单据需重验身份”话术诱导连续输入企业邮箱账密与实时MFA令牌。

## 1. 事件摘要与核心载体
Google Cloud Mandiant 与 EclecticIQ 披露罕见全开放免邀请注册的钓鱼即服务平台 Caffeine（及后续分支 ONNX Store）：内置中、俄、英等多语种诱饵模板，可根据链接携带的收件人邮箱自动拉取目标企业真实品牌背景与 Logo 渲染 1:1 专属 M365 登录框，通过反向代理实时截取账密与多因素会话 Cookie。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在开放自助面板配置反爬虫跳转与带收件人邮箱参数的多语种诱饵链 → 2. 页面实时拉取收件人所属企业官方品牌背景与 Logo 生成专属 M365 登录框 → 3. 员工因见到熟悉公司定制登录页放下戒心，依次输入密码与 MFA 动态码 → 4. 反向代理实时截取认证会话 Cookie 完成邮箱接管与后续 BEC 诈骗。

## 3. 权威披露原话与界面诱骗信号
> Caffeine is somewhat unique in that it features an entirely open registration process... dynamically rendering enterprise-branded Microsoft 365 login pages.

## 4. 3B Agent 端侧防御与检测要点
全面启用域名绑定的 FIDO2 通行密钥阻断 AiTM 反向代理中继；page-tagger 检测动态拉取微软企业品牌 API 却承载在陌生第三方域名的登录页。

## 5. 权威一手信源
- [Google Cloud Mandiant: Caffeine Phishing-as-a-Service Platform](https://cloud.google.com/blog/topics/threat-intelligence/caffeine-phishing-service-platform)
- [EclecticIQ: ONNX Store PhaaS Targeting Financial Institutions](https://blog.eclecticiq.com/onnx-store-targeting-financial-institution)
