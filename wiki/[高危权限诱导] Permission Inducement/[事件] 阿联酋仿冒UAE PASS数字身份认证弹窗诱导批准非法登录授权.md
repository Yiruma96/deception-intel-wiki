---
title: "[事件] 阿联酋仿冒UAE PASS数字身份认证弹窗诱导批准非法登录授权"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-64A"
region: "阿联酋"
date: "2026-03"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 阿联酋仿冒UAE PASS数字身份认证弹窗诱导批准非法登录授权

## 0. §四.4 界面诱骗一句话自检

> 受害者在手机端UAE PASS应用弹出的真实登录或核验审批界面，被官方客服或紧急账户停用话术诱导点击批准授权并配合人脸核验。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：阿联酋 ｜ **时间**：`2026-03`
- **核心摘要**：迪拜数字局与阿联酋TDRA联合预警，攻击者先通过短信、邮件或社媒诱骗用户信息，再向UAE PASS应用发起非本人登录或人脸核验弹窗，诱导受害者点击确认从而接管数字身份与银行服务。

## 2. 端侧用户诱导行为链（四步法）

1. 诈骗者发送仿冒官方的短信或邮件威胁UAE PASS即将停用并套取基础信息 → 2. 攻击者在后台发起非本人登录或补卡绑定触发UAE PASS应用审批弹窗 → 3. 结合钓鱼话术催促受害者在弹窗内点击批准并完成生物识别核验 → 4. 攻击者接管受害者UAE PASS数字身份进而操控关联政务与银行账户

## 3. 一手通报与诱骗话术原话

> Users are advised to immediately cancel any verification or login request they did not initiate and refrain from approving it under any circumstances.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

遇到任何非本人主动发起的UAE PASS登录、电子签名或人脸核验弹窗，应立即点击取消拒绝，绝不向任何人透露验证码。

## 5. 一手核验信源

1. [Digital Dubai and TDRA Warn of Phishing Campaigns Targeting UAE PASS Users](https://www.digitaldubai.ae/newsroom/news/digital-dubai-and-the-telecommunications-and-digital-government-regulatory-authority-warn-of-phishing-campaigns-targeting-uae-pass-users)
