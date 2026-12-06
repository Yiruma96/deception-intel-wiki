---
title: "[事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球旅游业"
date: "2026-05"
ui_self_check: "受害者在仿 Booking.com 登录页，被“特惠预订/核验支付卡”话术诱导输入账密与支付卡信息。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 Booking.com 登录页，被“特惠预订/核验支付卡”话术诱导输入账密与支付卡信息。

## 1. 事件摘要与核心载体
Check Point 2026 年 5 月旅游业安全报告显示旅游钓鱼周均攻击 3 年激增 122%（单月新注 47,318 个旅游域名，如 `bookingni[.]com`），完整复刻 Booking.com 登录流程并串接信用卡采集页。

## 2. 端侧交互行为链（4 阶段）
1. 收到高仿预订确认或特惠邮件/广告 → 2. 点击进入仿冒域名 `bookingni[.]com` → 3. 在高仿 Booking 登录页输入账号密码 → 4. 随后在支付核验页提交信用卡信息。

## 3. 权威披露原话与界面诱骗信号
> bookingni[.]com reproduces the Booking.com sign-in flow to harvest credentials and payment card details.

## 4. 3B Agent 端侧防御与检测要点
核验订房网站真实主域名拼写，端侧密码管理器拒绝在形近仿冒域名自动填充凭证。

## 5. 权威一手信源
- [Check Point: Travel Phishing & Cyber Attacks Surging in 2026](https://blog.checkpoint.com/research/travel-phishing-and-cyber-attacks-are-surging-in-2026-growing-122-over-the-last-3-years-heres-what-cyber-criminals-are-actually-doing/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WebPhish_BookingExtranetClone_a8602645|[sample] WebPhish_BookingExtranetClone_a8602645（154KB像素级克隆Booking.com酒店Extranet后台订单页Mantra Bunbury与拆分字符串/api/event遥测）]]（`sha256:a8602645ad4c` · 本地实样已落盘）
