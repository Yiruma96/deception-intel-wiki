---
title: "[事件] 仿冒QuickBooks付款回执审阅页分步诱导财务提交账号密码"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2026-07"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 仿冒QuickBooks付款回执审阅页分步诱导财务提交账号密码

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒Intuit QuickBooks的分步登录页面上，被“发票已支付，点击查看收据”的财务对账通知诱导依次输入工作邮箱与密码，造成企业财务系统账号凭据泄露。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-07`
- **核心摘要**：钓鱼邮件冒充QuickBooks发送发票已支付通知，点击“View Receipt”后跳转至高仿Intuit分步登录页，先收邮箱再诱填密码，借财务对账场景窃取会计系统凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者向企业财务发送高仿QuickBooks付款确认HTML邮件，列明逼真的发票编号、金额与交易ID → 2. 受害者点击醒目的“View Receipt”按钮核对付款明细 → 3. 链接跳转至高度还原Intuit界面的钓鱼站，第一步要求输入邮箱或用户ID → 4. 页面随后进入第二步密码输入框诱导提交登录密码，完成财务系统凭据窃取

## 3. 一手通报与诱骗话术原话

> The phishing email claims that a payment for a QuickBooks invoice has been successfully received, using the subject line: Payment Received — Invoice #INV-xxxx Has Been Paid.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

收到意外发票或付款回执通知时切勿点击邮件内按钮，应直接登录官方QuickBooks后台核对账目并启用多因素认证。

## 5. 一手核验信源

1. [QuickBooks Payment Confirmation Phishing Campaign Targets Business Users - MailGuard](https://www.mailguard.com.au/blog/quickbooks-payment-confirmation-phishing-campaign-targets-business-users)
2. [36.5% Spike in Phishing Attacks Leveraging QuickBooks' Domain - KnowBe4 Blog](https://blog.knowbe4.com/invoice-or-impersonation-36.5-spike-in-phishing-attacks-leveraging-quickbooks-legitimate-domain-in-2025)
