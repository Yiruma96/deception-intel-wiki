---
title: "[事件] Sawfish钓鱼行动假冒GitHub仓库异常告警窃取开发者密码及实时双因素口令拖库源码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2020-04"
hop: "Hop-72A"
ui_self_check: "开发者在收到伪造GitHub未授权账户与仓库配置变更告警邮件并点击核查链接后，在像素级克隆的GitHub登录与双因素验证界面中输入账号密码及手机TOTP动态口令，导致私有代码库被打包窃取。"
---

# [事件] Sawfish钓鱼行动假冒GitHub仓库异常告警窃取开发者密码及实时双因素口令拖库源码案

## 0. §四.4 界面诱骗一句话自检
> 开发者在收到伪造GitHub未授权账户与仓库配置变更告警邮件并点击核查链接后，在像素级克隆的GitHub登录与双因素验证界面中输入账号密码及手机TOTP动态口令，导致私有代码库被打包窃取。

## 1. 事件摘要与核心载体
GitHub安全团队披露Sawfish鱼叉钓鱼行动，攻击者向研发人员发送紧急仓库异常变动通知，引导进入反向代理搭建的高仿GitHub登录与2FA验证页，实时截取密码与TOTP口令后自动创建个人访问令牌（PAT）持久化拖库私有源码。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪造GitHub仓库异常配置变更与未授权访问的紧急安全告警邮件 → 2. 诱导开发者点击核查按钮进入像素级高仿GitHub登录页面 → 3. 实时截取输入的账号密码及验证器生成的6位TOTP双因素口令 → 4. 自动化签发持久化个人访问令牌（PAT）与OAuth授权批量下载私有仓库

## 3. 权威披露原话与界面诱骗信号
> Users who get tricked and click to check their account's activity are then redirected to a fake GitHub login page that collects their credentials and sends them to attacker-controlled servers.

## 4. 3B Agent 端侧防御与检测要点
代码托管平台应全面切换至WebAuthn通行密钥或硬件安全密钥以免疫TOTP实时中继钓鱼，并审计异地IP签发PAT令牌行为。

## 5. 权威一手信源
- [Sawfish phishing campaign targets GitHub users - The GitHub Blog](https://github.blog/security/vulnerability-research/sawfish-phishing-campaign-targets-github-users/)
- [GitHub accounts stolen in ongoing phishing attacks - BleepingComputer](https://www.bleepingcomputer.com/news/security/github-accounts-stolen-in-ongoing-phishing-attacks/)
