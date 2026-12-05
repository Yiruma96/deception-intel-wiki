---
title: "[事件] 中东仿冒运营商5G与eSIM升级门户诱填卡密并骗点核验推送换卡"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "中东(META)"
date: "2025-03"
ui_self_check: "受害者在仿冒政务/保险/运营商门户输入身份证、手机号与银行卡，并被客服话术诱导批准 eSIM 换卡核验致短信 OTP 被劫。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 中东仿冒运营商5G与eSIM升级门户诱填卡密并骗点核验推送换卡

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒政务/保险/运营商门户输入身份证、手机号与银行卡，并被客服话术诱导批准 eSIM 换卡核验致短信 OTP 被劫。

## 1. 事件摘要与核心载体
Group-IB 2025 年 3 月披露单一诈骗网络关联逾 80 个中东高仿门户域名（61% 案件损 270–5,400 美元、最高超 16 万美元），套取证件与卡号后发起远程 eSIM 补换，再诱骗受害者点击批准官方推送核验从而接管手机号码。

## 2. 端侧交互行为链（4 阶段）
1. 点击广告或短信进入高仿运营商/政务 5G 升级门户 → 2. 输入身份证、手机号与银行卡完成“升级验证” → 3. 攻击者后台触发远程 eSIM 补卡请求 → 4. 诱骗受害者批准运营商推送验证弹窗，接管短信 OTP 盗刷。

## 3. 权威披露原话与界面诱骗信号
> deceive victims into approving the verification request

## 4. 3B Agent 端侧防御与检测要点
收到运营商发来的“eSIM 换卡/补卡确认推送”若非本人主动申请务必立即拒绝并致电运营商锁卡。

## 5. 权威一手信源
- [Group-IB: The Evolution of SIM Swapping Fraud (eSIM)](https://www.group-ib.com/blog/the-evolution-of-sim-swapping-fraud-how-fraudsters-bypass-security-layers/)
