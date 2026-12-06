---
title: "[事件] PoisonSeed团伙假冒Mailchimp与SendGrid投诉停权通知诱导运营人员输入密码导出用户名单案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2025-03"
hop: "Hop-72A"
ui_self_check: "企业营销运营人员在高仿Mailchimp或SendGrid登录界面中，被发信账户因垃圾邮件投诉已被限制权限需立即登录核验的话术诱导，忽略密码管理器未自动填充的异常而手动输入账号密码与一次性验证码。"
---

# [事件] PoisonSeed团伙假冒Mailchimp与SendGrid投诉停权通知诱导运营人员输入密码导出用户名单案

## 0. §四.4 界面诱骗一句话自检
> 企业营销运营人员在高仿Mailchimp或SendGrid登录界面中，被发信账户因垃圾邮件投诉已被限制权限需立即登录核验的话术诱导，忽略密码管理器未自动填充的异常而手动输入账号密码与一次性验证码。

## 1. 事件摘要与核心载体
PoisonSeed团伙针对企业营销与加密行业运营人员发送Mailchimp及SendGrid投诉停权钓鱼信，诱导其在高仿登录框手动输入密码与OTP，两分钟内自动化导出全量客户邮件列表并创建API密钥，借企业真实发信通道群发钱包助记词钓鱼信。

## 2. 端侧交互行为链（4 阶段）
1. 定向发送发信账户因垃圾邮件投诉被暂停权限的紧急合规审查邮件 → 2. 诱导运营人员在克隆登录页忽略密码库未自动填充信号手动输入凭据 → 3. 实时中继一次性动态口令后将前端页面挂起拖延时间 → 4. 后台两分钟内导出全量客户订阅名单并生成持久化API密钥群发钓鱼邮件

## 3. 权威披露原话与界面诱骗信号
> Once their credentials are stolen, the attackers export mailing lists and generate new API keys to maintain access to the hijacked account

## 4. 3B Agent 端侧防御与检测要点
将密码管理器因域名不匹配拒绝自动填充作为端侧强阻断信号，严格限制营销平台API密钥签发与全量联系人导出权限。

## 5. 权威一手信源
- [PoisonSeed phishing campaign behind emails with wallet seed phrases - BleepingComputer](https://www.bleepingcomputer.com/news/security/poisonseed-phishing-campaign-behind-emails-with-wallet-seed-phrases/)
- [Dissecting a recent MailChimp phishing attack - Push Security](https://pushsecurity.com/blog/dissecting-a-recent-mailchimp-phishing-attack)
