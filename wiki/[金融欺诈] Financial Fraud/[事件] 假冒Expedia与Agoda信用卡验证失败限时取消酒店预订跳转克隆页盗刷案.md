---
title: "[事件] 假冒Expedia与Agoda信用卡验证失败限时取消酒店预订跳转克隆页盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2026-03"
hop: "Hop-73A"
ui_self_check: "受害者在邮件链接跳转的高仿Expedia或Agoda订单支付验证网页上，被信用卡预授权失败将在二十四小时内取消房间的紧急话术恐吓，输入了银行卡号、安全码与动态验证码。"
---

# [事件] 假冒Expedia与Agoda信用卡验证失败限时取消酒店预订跳转克隆页盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在邮件链接跳转的高仿Expedia或Agoda订单支付验证网页上，被信用卡预授权失败将在二十四小时内取消房间的紧急话术恐吓，输入了银行卡号、安全码与动态验证码。

## 1. 事件摘要与核心载体
Akamai披露针对在线酒店住客的精细钓鱼行动：攻击者利用失陷酒店侧泄露的真实预订数据向旅客发送仿冒Expedia与Agoda的紧急邮件，谎称信用卡预授权失败将在24小时内取消预订，诱导住客在克隆重付页面交出卡密与3DS码。

## 2. 端侧交互行为链（4 阶段）
1. 获取住客真实姓名、入住日期与预订编号后伪造Expedia或Agoda官方通知 → 2. 以支付处理异常且24小时内未重新核验即取消房源为由制造恐慌 → 3. 诱导住客点击邮件按钮跳转至展示其真实订单详情的克隆验证页面 → 4. 骗取住客在表单中重新输入信用卡全套信息与3DS安全验证码实时盗刷

## 3. 权威披露原话与界面诱骗信号
> Expedia: Payment processing error for reservation #1234567. Update payment method now.

## 4. 3B Agent 端侧防御与检测要点
端侧反钓鱼智能体应检测邮件外链的仿冒预订平台域名，对渲染限时取消倒计时并索要信用卡二次验证的网页实施拦截，引导回官方应用查单。

## 5. 权威一手信源
- [Unmasking a Sophisticated Phishing Campaign That Targets Hotel Guests - Akamai](https://www.akamai.com/blog/security-research/sophisticated-phishing-campaign-targeting-hospitality)
- [Hotel Booking Confirmation Phishing — How to Spot Fake Reservation Emails - Lock Pub](https://lock.pub/en/blog/hotel-booking-phishing-prevention)
