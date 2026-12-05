---
title: "[事件] 0ktapus向百三十家科技企业员工发排班与密码过期短信导流高仿Okta登录页窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国为主（Twilio等逾130家企业）"
date: "2022-08"
ui_self_check: "企业员工在手机短信点开的包含本公司名称的高仿Okta单点登录与验证码输入网页界面，被“排班变动或密码即将过期须立即核验”话术诱导，连续提交企业SSO账密与实时动态口令。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 0ktapus向百三十家科技企业员工发排班与密码过期短信导流高仿Okta登录页窃密

## 0. §四.4 界面诱骗一句话自检
> 企业员工在手机短信点开的包含本公司名称的高仿Okta单点登录与验证码输入网页界面，被“排班变动或密码即将过期须立即核验”话术诱导，连续提交企业SSO账密与实时动态口令。

## 1. 事件摘要与核心载体
Group-IB 披露攻陷 Twilio、Cloudflare（未遂/阻断）等逾 130 家企业共 9,931 个员工账户的 0ktapus 身份钓鱼战役：向员工手机精准发送含公司名加 `-sso`/`-okta` 定制域名的通知短信，导流至复刻企业专属 Okta 登录页，员工输入账密与 OTP 瞬间由 Telegram Bot 实时回传给攻击者在令牌有效期内抢登内网并横向渗透下游客户。

## 2. 端侧交互行为链（4 阶段）
1. 搜集目标科技企业员工手机号发送带公司名 `-okta`/`-vpn` 域名的紧急通知短信 → 2. 点击进入像素级复刻所属企业 Okta 员工单点登录与双因素验证码表单 → 3. 员工依次填入企业 SSO 账号密码与手机验证器一次性动态码 → 4. 钓鱼套件经 Telegram 机器人秒级回传凭据抢登内网并实施横向供应链渗透。

## 3. 权威披露原话与界面诱骗信号
> Over 130 organizations have been compromised in a sophisticated attack using simple phishing kits going after Okta identity credentials.

## 4. 3B Agent 端侧防御与检测要点
企业 IAM 强制从短信/TOTP 动态码升级至域名绑定的 WebAuthn/FIDO2 通行密钥（如 Cloudflare 借硬密钥成功免疫同波次攻击），端侧短信网关拦截 `-okta`/`-sso` 新注册仿冒域。

## 5. 权威一手信源
- [Group-IB: Roasting 0ktapus Phishing Campaign Targeting Okta Credentials](https://www.group-ib.com/blog/0ktapus/)
