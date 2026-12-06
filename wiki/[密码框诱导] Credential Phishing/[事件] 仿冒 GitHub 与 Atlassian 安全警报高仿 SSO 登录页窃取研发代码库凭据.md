---
title: "[事件] 仿冒 GitHub 与 Atlassian 安全警报高仿 SSO 登录页窃取研发代码库凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-62B"
region: "Global"
date: "2022-09"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 仿冒 GitHub 与 Atlassian 安全警报高仿 SSO 登录页窃取研发代码库凭据

## 0. §四.4 界面诱骗一句话自检

> 研发人员在伪造CircleCI/Atlassian/GitHub安全警报邮件跳转的克隆版SSO登录界面中，被条款更新与安全警报话术诱导输入账号密码与2FA动态口令，导致私有仓库被批量窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Global ｜ **时间**：`2022-09`
- **核心摘要**：攻击者注册 circle-ci[.]com、verify-atlassian[.]com 等高仿域名，向研发人员发送伪造的 CircleCI 条款更新或 Atlassian/GitHub 安全警报邮件，诱使其在克隆版 SSO 登录界面输入账号密码与动态口令，继而批量克隆私有代码仓库。

## 2. 端侧用户诱导行为链（四步法）

1. 研发人员收到伪造的 CI/CD 或代码托管安全警报邮件 → 2. 点击链接跳转仿冒域名的 GitHub/Atlassian SSO 登录页 → 3. 输入开发账号密码与一次性 2FA 验证码 → 4. 攻击者通过代理登入并窃取私有仓库及添加持久化账号

## 3. 一手通报与诱骗话术原话

> To verify that you're not entering credentials in a phishing site, confirm that the URL in the address bar is https://github.com/login.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

研发团队应强制启用 WebAuthn 硬件安全密钥，并在端侧利用密码管理器严格校验域名匹配，拒绝在非官方域名手动输入代码库凭据。

## 5. 一手核验信源

1. [Security alert: new phishing campaign targets GitHub users - GitHub Blog](https://github.blog/news-insights/company-news/security-alert-new-phishing-campaign-targets-github-users/)
2. [SECURITY ALERT: Phishing Emails Targeting Atlassian Customers - Atlassian](https://community.atlassian.com/forums/discussion/2396415/security-alert-phishing-emails-targeting-atlassian-customers)
