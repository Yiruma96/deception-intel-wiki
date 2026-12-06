---
title: "[事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "瑞士"
date: "2026-10"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿Swiss Post快递与TWINT收款确认网页及跳转的假银行页面中，被“快递代收打款至TWINT”话术诱导输入信用卡号与网银登录凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：瑞士 ｜ **时间**：`2026-10`
- **核心摘要**：诈骗者假冒分类信息买家或快递通知，谎称通过Swiss Post代收并直接打款至TWINT，发送伪造链接或二维码，引导受害者在逼真的TWINT及银行钓鱼网页输入信用卡与网银凭据实施盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充买家或Swiss Post发送含二维码或链接的收款/包裹通知 → 2. 受害者打开高仿Swiss Post与TWINT收款确认网页 → 3. 在跳转的假银行页面输入信用卡号或网银登录凭据 → 4. 攻击者盗取卡密并接管TWINT及网银账户

## 3. 一手通报与诱骗话术原话

> In reality, however, these links lead to the same fraudulent phishing pages, where victims are tricked into entering their e-banking credentials.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿扫描陌生人发来的TWINT收款二维码或点击短信包裹链接，核验包裹与收款务必手动打开官方App。

## 5. 一手核验信源

1. [Week 42: New hotel booking phishing scam targets TWINT accounts - NCSC/BACS](https://www.bacs.admin.ch/en/26w42-en)
2. [Week 34: Phishing text messages about fake parcel notifications - NCSC/BACS](https://www.bacs.admin.ch/en/25w34-en)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Hook_TWINT_SwissPayment_ZeroLauncher_33Perm_2da37752|Android 2024-12 Hook 仿瑞士国民支付 TWINT（33 权限零桌面图标 + 三高危组件网银覆盖实样）]]（`2da377529967`，`Android`，永久落盘验证）
