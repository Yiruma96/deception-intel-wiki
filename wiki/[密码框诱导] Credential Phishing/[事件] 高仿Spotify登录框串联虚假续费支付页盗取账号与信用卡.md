---
title: "[事件] 高仿Spotify登录框串联虚假续费支付页盗取账号与信用卡"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2025-07"
ui_self_check: "受害者在仿 Spotify 登录及续费页，被“账单/会员核验”话术诱导输入账密与信用卡号。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 高仿Spotify登录框串联虚假续费支付页盗取账号与信用卡

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 Spotify 登录及续费页，被“账单/会员核验”话术诱导输入账密与信用卡号。

## 1. 事件摘要与核心载体
Check Point 2025 Q2 品牌钓鱼报告指出 Spotify 重返全球前四被仿品牌（占 6%）：经云端中转页引导进入高仿 Spotify 登录框先套取账号密码，随即跳转假账单续费页收割信用卡信息。

## 2. 端侧交互行为链（4 阶段）
1. 点击仿冒会员异常通知链接 → 2. 经 Cloudflare Workers 中转跳转 → 3. 在高仿 Spotify 登录框输入账号密码 → 4. 自动跳转假续费页填入信用卡信息。

## 3. 权威披露原话与界面诱骗信号
> Victims were asked to enter their usernames and passwords, which were then funneled to a fake payment page that attempted to steal credit card details as well.

## 4. 3B Agent 端侧防御与检测要点
流媒体账单异常请直接打开官方 App 核对，端侧拦截非官方域名仿冒登录框紧跟信用卡表单的两段式钓鱼。

## 5. 权威一手信源
- [Check Point: Phishing Trends Q2 2025 (Spotify & Microsoft)](https://blog.checkpoint.com/research/phishing-trends-q2-2025-microsoft-maintains-top-spot-spotify-reenters-as-a-prime-target/)
