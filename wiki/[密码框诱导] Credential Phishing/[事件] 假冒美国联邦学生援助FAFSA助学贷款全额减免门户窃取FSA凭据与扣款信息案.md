---
title: "[事件] 假冒美国联邦学生援助FAFSA助学贷款全额减免门户窃取FSA凭据与扣款信息案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国"
date: "2024-04"
hop: "Hop-75A"
ui_self_check: "借款人在假冒联邦学生援助计划贷款减免申请门户界面中，被政策窗口即将关闭需立即登录提交减免登记的话术诱导，输入联邦学生援助账号密码与银行代扣卡信息。"
---

# [事件] 假冒美国联邦学生援助FAFSA助学贷款全额减免门户窃取FSA凭据与扣款信息案

## 0. §四.4 界面诱骗一句话自检
> 借款人在假冒联邦学生援助计划贷款减免申请门户界面中，被政策窗口即将关闭需立即登录提交减免登记的话术诱导，输入联邦学生援助账号密码与银行代扣卡信息。

## 1. 事件摘要与核心载体
美国联邦贸易委员会与教育部通报助学贷款减免钓鱼骗局，诈骗团伙紧随联邦债务减免新闻群发短信与语音通知，诱导毕业生访问高仿援助申请门户交出联邦身份账号密码并支付高额虚假代办费。

## 2. 端侧交互行为链（4 阶段）
1. 紧随助学贷款新政群发名额有限需立即登记减免的紧急通知 → 2. 引导借款人打开仿冒联邦学生援助风格的在线申请页面 → 3. 诱骗输入联邦学生援助登录账号密码并接管后台联系资料 → 4. 在后续页面绑定银行卡收取数百美元虚假建档费与月度托管费

## 3. 权威披露原话与界面诱骗信号
> Never share your FSA ID login information. Only scammers say they need it to help you.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应核验联邦助学门户官方域名，对在非政务站点索要联邦学生身份凭据与代办手续费的表单予以拦截。

## 5. 权威一手信源
- [Scammers follow the news about student loan forgiveness - FTC Consumer Advice](https://consumer.ftc.gov/consumer-alerts/2024/04/scammers-follow-news-about-student-loan-forgiveness)
- [Avoiding Student Aid Scams - Federal Student Aid](https://studentaid.gov/resources/scams)
