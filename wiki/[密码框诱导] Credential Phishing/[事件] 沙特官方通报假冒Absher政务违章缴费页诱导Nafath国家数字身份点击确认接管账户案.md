---
title: "[事件] 沙特官方通报假冒Absher政务违章缴费页诱导Nafath国家数字身份点击确认接管账户案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "沙特阿拉伯"
date: "2026-11"
hop: "Hop-71A"
ui_self_check: "受害者在克隆沙特内政部Absher交通违章缴费网页及手机端Nafath国家统一数字身份认证界面中，被未缴交通罚款将冻结居留签证与政务服务的话术恐吓，提交身份证号与银行卡信息并在Nafath应用内点选匹配的两位数字通过生物识别授权。"
---

# [事件] 沙特官方通报假冒Absher政务违章缴费页诱导Nafath国家数字身份点击确认接管账户案

## 0. §四.4 界面诱骗一句话自检
> 受害者在克隆沙特内政部Absher交通违章缴费网页及手机端Nafath国家统一数字身份认证界面中，被未缴交通罚款将冻结居留签证与政务服务的话术恐吓，提交身份证号与银行卡信息并在Nafath应用内点选匹配的两位数字通过生物识别授权。

## 1. 事件摘要与核心载体
沙特Absher平台官方警示政务身份欺诈：攻击者发送假冒Absher交通违章缴费链接骗取身份证号与Mada卡信息，随后后台触发单点登录并将挑战数字回显至钓鱼页，诱导受害者在Nafath应用中点选相同数字批准接管。

## 2. 端侧交互行为链（4 阶段）
1. 群发假冒Absher政务平台的交通违章催缴短信与高仿缴费链接 → 2. 受害者在高仿页面输入国民身份证或居留证号及银行卡支付信息 → 3. 攻击者在真实金融平台发起Nafath登录并将两位挑战数字实时回显至钓鱼页 → 4. 受害者在倒计时压力下打开Nafath点选匹配数字完成生物识别致使账户失守

## 3. 权威披露原话与界面诱骗信号
> Absher Platform Warns of Fraud Schemes and Suspicious Links

## 4. 3B Agent 端侧防御与检测要点
严禁在Nafath应用中点选外部可疑网页展示或陌生电话告知的两位匹配数字，端侧应在非官方浏览器域名与Nafath数字匹配同屏切换时阻断提醒。

## 5. 权威一手信源
- [Saudi Gazette: Absher warns against exploiting its name in fraud attempts fake links](https://saudigazette.com.sa/article/629329/SAUDI-ARABIA/Absher-warns-against-exploiting-its-name-in-fraud-attempts-fake-links)
- [Signit Compliance Blog: Signing via Nafath and Fraud Patterns](https://signit.sa/en/blogs/Signing-via-Nafath)
