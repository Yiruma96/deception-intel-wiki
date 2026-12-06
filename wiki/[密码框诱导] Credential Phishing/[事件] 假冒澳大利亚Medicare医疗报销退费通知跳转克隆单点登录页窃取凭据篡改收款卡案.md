---
title: "[事件] 假冒澳大利亚Medicare医疗报销退费通知跳转克隆单点登录页窃取凭据篡改收款卡案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "澳大利亚"
date: "2026-06"
hop: "Hop-75A"
ui_self_check: "参保居民在短信链接跳转的克隆澳大利亚公共医疗报销核验与单点登录界面中，被名下有一笔未入账医疗退费需更新收款账户的话术诱导，输入政务通行证密码与动态验证码。"
---

# [事件] 假冒澳大利亚Medicare医疗报销退费通知跳转克隆单点登录页窃取凭据篡改收款卡案

## 0. §四.4 界面诱骗一句话自检
> 参保居民在短信链接跳转的克隆澳大利亚公共医疗报销核验与单点登录界面中，被名下有一笔未入账医疗退费需更新收款账户的话术诱导，输入政务通行证密码与动态验证码。

## 1. 事件摘要与核心载体
澳大利亚联邦服务署发布医疗报销专项反钓鱼通告，攻击者群发未结清医疗补贴短信与二维码，诱导居民在像素级复刻的政务登录框输入凭据与验证码，随后登录真实后台篡改退费收款银行账户。

## 2. 端侧交互行为链（4 阶段）
1. 群发医疗报销退费失败或医保卡过期需核验的短信与邮件 → 2. 诱导点击链接进入克隆澳大利亚公共服务登录与报销表单页 → 3. 实时截取参保人输入的账号密码及双因素短信验证码 → 4. 接管官方服务后台修改绑定银行账号盗领政府补贴与退费

## 3. 权威披露原话与界面诱骗信号
> We won't ask you to: click on a link in a text message or email to get a payment or rebate; copy a URL or scan a QR code to log into your Medicare online account

## 4. 3B Agent 端侧防御与检测要点
端侧检测模块应对短信直跳公共医疗退费登录页实施品牌与域名一致性核查，阻断实时代理截取双因素口令。

## 5. 权威一手信源
- [Medicare phishing scams - Services Australia](https://www.servicesaustralia.gov.au/medicare-phishing-scams?context=60271)
- [Australian Taxation Office and myGov impersonation scams - Scamwatch](https://www.scamwatch.gov.au/about-us/news-and-alerts/australian-taxation-office-ato-and-mygov-impersonation-scams)
