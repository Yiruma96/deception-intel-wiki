---
title: "[事件] 假冒Cloudflare账户异常与安全设置核验通知诱导运维管理员在克隆控制台输入凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2025-10"
hop: "Hop-72A"
ui_self_check: "企业运维管理员在收到伪装Cloudflare官方通知的异常活动告警后，点击审查安全设置按钮并在像素级克隆的Cloudflare控制台登录框中输入管理员邮箱、密码与动态验证码。"
---

# [事件] 假冒Cloudflare账户异常与安全设置核验通知诱导运维管理员在克隆控制台输入凭据案

## 0. §四.4 界面诱骗一句话自检
> 企业运维管理员在收到伪装Cloudflare官方通知的异常活动告警后，点击审查安全设置按钮并在像素级克隆的Cloudflare控制台登录框中输入管理员邮箱、密码与动态验证码。

## 1. 事件摘要与核心载体
攻击者伪造Cloudflare帮助中心紧急安全通知，诱导企业管理员点击Review Security Settings按钮打开高仿控制台登录面板，截取管理员凭据与OTP后自动重定向回真实门户掩盖异样，企图劫持企业DNS解析与API网关。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪装Cloudflare官方通知的账户异常活动与安全设置审查邮件 → 2. 诱导运维管理员点击Review Security Settings按钮跳转仿冒站点 → 3. 在像素级克隆的控制台登录框窃取管理员凭据与动态口令 → 4. 自动重定向至真实控制台消除怀疑并后台篡改企业DNS解析记录

## 3. 权威披露原话与界面诱骗信号
> opens a counterfeit Cloudflare login page that asks for email and password, then forwards the user to the genuine Cloudflare portal, creating the false impression of a normal sign-in.

## 4. 3B Agent 端侧防御与检测要点
云DNS与基础设施管理后台必须强制绑定FIDO2物理安全密钥，阻断任何非官方域名的控制台密码输入。

## 5. 权威一手信源
- [Cloudflare customers targeted with fake security notice - MailGuard](https://www.mailguard.com.au/blog/cloudflare-customers-targeted-with-fake-security-notice)
- [The mechanics of a sophisticated phishing scam and how we stopped it - Cloudflare Blog](https://blog.cloudflare.com/2022-07-sms-phishing-attacks/)
