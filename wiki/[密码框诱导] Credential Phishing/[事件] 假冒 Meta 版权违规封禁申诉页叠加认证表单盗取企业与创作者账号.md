---
title: "[事件] 假冒 Meta 版权违规封禁申诉页叠加认证表单盗取企业与创作者账号"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-62B"
region: "US / EU / Global"
date: "2025-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 假冒 Meta 版权违规封禁申诉页叠加认证表单盗取企业与创作者账号

## 0. §四.4 界面诱骗一句话自检

> 企业与创作者在克隆版Meta隐私中心申诉页与弹出的登录验证模态框中，被“版权侵权不申诉将永久删除主页”威胁话术诱导提交账号密码与2FA验证码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：US / EU / Global ｜ **时间**：`2025-05`
- **核心摘要**：攻击者冒充 Meta 发送版权侵权或品牌政策违规警告邮件，威胁不申诉将永久删除主页；受害者点击“Verify Content”后进入克隆版 Meta Privacy Center 申诉表单，被分步诱导输入账号密码与二次验证码导致主页被劫持。

## 2. 端侧用户诱导行为链（四步法）

1. 收到高仿 Meta 版权/品牌违规即将封号通知 → 2. 点击申诉按钮进入克隆版 Meta 隐私中心页面 → 3. 填写“违规申诉确认”表单并弹出登录验证框 → 4. 提交账密与验证码后企业广告及主页权限遭接管

## 3. 一手通报与诱骗话术原话

> Failure to do so may result in delays in processing your appeal, which could lead to your page and account being permanently deleted.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应校验申诉页面域名是否归属官方 facebook.com/meta.com 根域，并提示用户仅在官方应用内“支持收件箱”核查违规通知。

## 5. 一手核验信源

1. [New Facebook Copyright Infringement Phishing Campaign - Check Point Blog](https://blog.checkpoint.com/security/new-facebook-copyright-infringement-phishing-campaign/)
2. [Facebook Business Page Phishing Scam Targets Small Businesses with Convincing 'Policy Violation' Emails - Bitdefender](https://www.bitdefender.com/en-gb/blog/hotforsecurity/facebook-business-page-phishing-scam-targets-small-businesses-with-convincing-policy-violation-emails)
