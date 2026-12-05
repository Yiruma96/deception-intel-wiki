---
title: "[事件] Payroll Pirates恶意广告仿冒Okta登录组件窃取SSO篡改Workday薪资"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国企业"
date: "2025-05"
ui_self_check: "受害者在仿 Okta 登录组件页，被 HR/薪酬门户广告诱导输入 SSO 账密与 MFA，致 Workday 薪资被改。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Payroll Pirates恶意广告仿冒Okta登录组件窃取SSO篡改Workday薪资

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 Okta 登录组件页，被 HR/薪酬门户广告诱导输入 SSO 账密与 MFA，致 Workday 薪资被改。

## 1. 事件摘要与核心载体
Okta 威胁情报披露攻击团伙 O-TA-054（Payroll Pirates）于 2025 年 4 月通过 Google 恶意广告截流搜索企业薪酬门户的员工，展示像素级高仿目标企业 Okta Sign-In Widget 窃取账密与 MFA 后篡改发薪卡。

## 2. 端侧交互行为链（4 阶段）
1. 员工搜索公司 HR/Workday 门户点击置顶恶意广告 → 2. 进入高仿本企业 Okta 登录组件界面 → 3. 输入 SSO 账密并被实时轮询窃取 MFA → 4. 攻击者登录 Workday 修改工资直存账户。

## 3. 权威披露原话与界面诱骗信号
> In an April 2025 campaign, O-TA-054 leveraged phishing pages that mimicked the Okta Sign-In Widget of the targeted organizations.

## 4. 3B Agent 端侧防御与检测要点
员工访问内部 HR/薪酬系统务必通过企业书签或桌面单点入口，严禁经搜索引擎广告登录 SSO。

## 5. 权威一手信源
- [Okta Threat Intelligence: Malvertising Targets Payroll Accounts](https://www.okta.com/blog/threat-intelligence/malvertising-phishing-attacks-target-payroll-accounts/)
