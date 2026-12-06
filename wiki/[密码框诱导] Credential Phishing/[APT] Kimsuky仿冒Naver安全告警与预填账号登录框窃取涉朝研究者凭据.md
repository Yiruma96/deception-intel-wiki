---
title: "[APT] Kimsuky仿冒Naver安全告警与预填账号登录框窃取涉朝研究者凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[APT]"
hop: "Hop-66B"
region: "韩国"
date: "2023-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Kimsuky仿冒Naver安全告警与预填账号登录框窃取涉朝研究者凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在点击“Naver客服”安全告警邮件后打开的高仿门户登录界面中，见输入框已预填本人邮箱账号并被“异地登录/容量已满需核验”话术诱导，直接输入真实密码提交给攻击者。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：韩国 ｜ **时间**：`2023-05`
- **核心摘要**：Kimsuky冒充Naver客服发送异地登录或邮箱已满告警邮件，引导涉朝研究者与记者访问预填其账号的高仿Naver及机构Webmail登录框，诱骗输入密码直接窃取凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充Naver Help向涉朝研究者与媒体人发送异地登录或邮箱已满安全告警邮件 → 2. 受害者点击邮件内“确认手机号/解除限制”按钮跳转至高仿登录页 → 3. 页面自动预填目标真实邮箱ID以增强可信度，诱导其输入密码 → 4. 提交后凭据直传攻击者服务器，用于长期窃听邮件与内网渗透

## 3. 一手通报与诱骗话术原话

> Naver Center: Unusual sign-in detected from an unfamiliar location — verify your phone number and account.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

收到门户安全告警时务必手动输入官方网址核查，切勿在邮件外链跳转且预填账号的登录框中输入密码。

## 5. 一手核验信源

1. [AhnLab ASEC: Web Page Disguised as a Naver Login Page](https://asec.ahnlab.com/en/47530/)
2. [AhnLab ASEC: Kimsuky Group's Phishing Attacks Targetting North Korea-Related Personnel](https://asec.ahnlab.com/en/52970/)
3. [AhnLab ASEC: Phishing Attacks Impersonating Famous Korean Banking Apps (Naver Help Lure)](https://asec.ahnlab.com/en/44680/)
