---
title: "[事件] 滥用Canva与Figma共享协作邀请诱导登录高仿微软SSO门户"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2025-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 滥用Canva与Figma共享协作邀请诱导登录高仿微软SSO门户

## 0. §四.4 界面诱骗一句话自检

> 受害者在看似正常的Canva或Figma设计文档共享页面及随后跳转的高仿Microsoft登录框中，被协作审阅通知诱导完成验证并输入企业邮箱密码，造成微软账号凭据泄露。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2025-03`
- **核心摘要**：攻击者滥用Canva与Figma等正规设计协作平台发送共享文档邀请，在人机验证后跳转至高仿Microsoft登录门户，借协作审阅紧迫感诱骗企业员工提交SSO凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者利用Canva、Figma或Lucidchart等合法设计平台创建含钓鱼跳转按钮的共享文档并发出协作邀请 → 2. 合法平台域名绕过传统邮件网关检测并直达员工收件箱 → 3. 受害者点击查看文档后先经过Cloudflare Turnstile人机验证以屏蔽安全扫描 → 4. 随后页面重定向至高仿Microsoft登录门户，诱骗员工输入企业SSO账密

## 3. 一手通报与诱骗话术原话

> Following completion of the verification test, the target is directed to an external phishing page, typically disguised as a Microsoft login portal, which attackers use to steal their credentials.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在浏览器端对从第三方协作平台外跳的SSO登录页实施域名一致性强校验，切勿在非官方微软域名下输入企业凭据。

## 5. 一手核验信源

1. [Inside the New Wave of Phishing Attacks Exploiting Trusted Design and Diagramming Tools - Abnormal Security](https://abnormal.ai/blog/phishing-attacks-using-design-diagramming-tools)
