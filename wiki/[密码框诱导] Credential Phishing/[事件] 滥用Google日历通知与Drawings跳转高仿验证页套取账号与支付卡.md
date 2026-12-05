---
title: "[事件] 滥用Google日历通知与Drawings跳转高仿验证页套取账号与支付卡"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/300品牌"
date: "2024-12"
ui_self_check: "受害者在仿 Google 日程与验证页，被“日程邀请/人机校验”话术诱导输入账号与支付信息。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 滥用Google日历通知与Drawings跳转高仿验证页套取账号与支付卡

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 Google 日程与验证页，被“日程邀请/人机校验”话术诱导输入账号与支付信息。

## 1. 事件摘要与核心载体
Check Point 2024 年 12 月观测到 4 周内超 4,000 封滥用 Google Calendar 通知的钓鱼邮件（波及约 300 品牌），经 Google Forms/Drawings 跳转假 reCAPTCHA 与仿冒验证页收集个人信息及支付卡号。

## 2. 端侧交互行为链（4 阶段）
1. 收到带日程链接的伪造 Google 日历通知 → 2. 经合法 Google Forms/Drawings 跳转 → 3. 通过假 reCAPTCHA 页面 → 4. 在仿冒验证表单填入账号与支付卡信息。

## 3. 权威披露原话与界面诱骗信号
> Once users reach said page, they are asked to complete a fake authentication process, enter personal information, and eventually provide payment details.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器对从合法云文档/日程页面二次跳转至陌生表单索要账号密码与银行卡的链路触发强告警。

## 5. 权威一手信源
- [Check Point: Google Calendar Notifications Bypassing Email Security](https://blog.checkpoint.com/securing-user-and-access/google-calendar-notifications-bypassing-email-security-policies/)
