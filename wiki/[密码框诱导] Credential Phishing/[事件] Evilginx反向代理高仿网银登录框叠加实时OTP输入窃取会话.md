---
title: "[事件] Evilginx反向代理高仿网银登录框叠加实时OTP输入窃取会话"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球企业与金融"
date: "2024-11"
ui_self_check: "受害者在反向代理高仿登录页，被正常认证流程诱导输入密码与实时 OTP，遭窃会话令牌接管账户。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Evilginx反向代理高仿网银登录框叠加实时OTP输入窃取会话

## 0. §四.4 界面诱骗一句话自检
> 受害者在反向代理高仿登录页，被正常认证流程诱导输入密码与实时 OTP，遭窃会话令牌接管账户。

## 1. 事件摘要与核心载体
Proofpoint 报告指出 78% 的组织遭遇基于 HTTP 客户端的账号接管（ATO）攻击，攻击者将自动化工具与 Evilginx 等 AiTM 反向代理结合，在高仿网银与企业页面实时中继密码与动态 OTP 截获会话。

## 2. 端侧交互行为链（4 阶段）
1. 点击钓鱼邮件进入 Evilginx 反向代理页 → 2. 实时透传用户输入的账号密码至官网 → 3. 弹出高仿实时动态 OTP 输入框骗取验证码 → 4. 同步截获有效会话令牌完成接管。

## 3. 权威披露原话与界面诱骗信号
> When paired with AiTM platforms like Evilginx, it enables credential, MFA token, and session token theft for unauthorized account access.

## 4. 3B Agent 端侧防御与检测要点
金融机构与高敏企业应加速向硬件绑定的 FIDO2 通行密钥演进，使中间人反代无法中继 OTP。

## 5. 权威一手信源
- [Proofpoint: HTTP Client Tools Exploitation for ATO Attacks](https://www.proofpoint.com/us/blog/threat-insight/http-client-tools-exploitation-account-takeover-attacks)
