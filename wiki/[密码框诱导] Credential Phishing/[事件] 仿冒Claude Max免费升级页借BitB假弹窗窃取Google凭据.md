---
title: "[事件] 仿冒Claude Max免费升级页借BitB假弹窗窃取Google凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2026-09"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 仿冒Claude Max免费升级页借BitB假弹窗窃取Google凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒Claude Max免费升级赠礼页面及页内绘制的BitB伪造Google登录弹窗中，被“限量名额且无需绑卡”话术诱导提交Google账号密码，导致账号与付费AI额度被盗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-09`
- **核心摘要**：钓鱼站以限量免费领取Claude Max订阅且无需绑卡为饵，禁用其他登录项迫使点击Google登录，在页内绘制BitB伪造地址栏弹窗，窃取Google账号及付费AI额度。

## 2. 端侧用户诱导行为链（四步法）

1. 受害者访问仿冒Claude Max免费升级活动页，看到递减剩余名额与“无需支付信息”的FAQ承诺 → 2. 页面屏蔽Apple登录与邮箱输入，强制引导点击Google登录按钮 → 3. 点击后网页在当前标签页内绘制带假锁标与Google地址栏的BitB伪造弹窗 → 4. 受害者完成假人机验证并输入Google账密，凭据与付费AI额度随即遭攻击者接管

## 3. 一手通报与诱骗话术原话

> Instead, it offers a free upgrade and asks you to sign in with your Google account. The fake giveaway claims that only a limited number of free Claude Max subscriptions remain.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

遇到第三方站内弹出的OAuth登录窗可尝试将其拖出当前浏览器边界验证真伪，并依托密码管理器域名校验与Passkey抵御BitB钓鱼。

## 5. 一手核验信源

1. [Fake Claude Max giveaway hides a Google account phishing trap - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/09/fake-claude-max-giveaway-hides-a-google-account-phishing-trap)
