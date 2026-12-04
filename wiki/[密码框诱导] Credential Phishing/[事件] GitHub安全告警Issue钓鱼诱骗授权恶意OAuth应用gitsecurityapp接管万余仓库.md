---
title: "[事件] GitHub安全告警Issue钓鱼诱骗授权恶意OAuth应用gitsecurityapp接管万余仓库"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/开发者"
date: "2025-03"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] GitHub安全告警Issue钓鱼诱骗授权恶意OAuth应用gitsecurityapp接管万余仓库

## 1. 事件摘要与核心载体
BleepingComputer 2025 年 3 月披露，继 Gitloker 勒索清库后，大规模恶意 OAuth 活动向近 12,000 个 GitHub 仓库提交伪造“异常登录安全告警”Issue，诱骗开发者点击链接在 GitHub 官方页面批准 `gitsecurityapp` 获取 `repo`/`delete_repo`/`workflow` 高危权限，即使改密开启 MFA 令牌依然有效。

## 2. 端侧交互行为链（4 阶段）
1. 自动化向近 1.2 万个目标仓库提交伪造“异常登录告警”的钓鱼 Issue → 2. 诱导开发者点击“重置密码/管理会话”跳转至 GitHub 官方 OAuth 授权页 → 3. 受害者误点批准赋予 `gitsecurityapp` 读写删库与修改工作流权限 → 4. 攻击者凭令牌窃取私有代码库、投毒 CI 流水线或删库勒索。

## 3. 权威披露原话与诱骗信号
> Security Alert: Unusual Access Attempt We have detected a login attempt on your GitHub account that appears to be from a new location or device

## 4. 3B Agent 端侧防御与检测要点
GitHub 官方安全告警绝不会通过公开仓库 Issue 通知或要求授权第三方 OAuth 应用；开发者应定期清理账户已授权 OAuth 应用并限制组织级第三方应用审批。

## 5. 权威一手信源
- [BleepingComputer: Fake 'Security Alert' Issues on GitHub Use OAuth App to Hijack Accounts](https://www.bleepingcomputer.com/news/security/fake-security-alert-issues-on-github-use-oauth-app-to-hijack-accounts/)
