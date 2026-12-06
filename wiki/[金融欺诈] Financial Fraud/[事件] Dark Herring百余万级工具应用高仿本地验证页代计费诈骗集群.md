---
title: "[事件] Dark Herring百余万级工具应用高仿本地验证页代计费诈骗集群"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球（70余国）"
date: "2022-01"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] Dark Herring百余万级工具应用高仿本地验证页代计费诈骗集群

## 0. §四.4 界面诱骗一句话自检

> 受害者在470款Play商店工具应用跳转的本地语言高仿验证页中，被“安全核验身份”话术诱导输入手机号，从而被静默开通月均15美元的运营商直接代计费订阅。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球（70余国） ｜ **时间**：`2022-01`
- **核心摘要**：Zimperium披露Dark Herring借470款功能正常的Play商店应用累计感染超1.05亿用户。应用启动后依据IP将用户导向本地语言验证页，谎称需输入手机号核验身份，实则绑定月均15美元的运营商代计费订阅。

## 2. 端侧用户诱导行为链（四步法）

1. 以具备基础功能的工具应用潜伏官方与第三方商店 → 2. 回传IP定位目标地区并加载高仿验证页 → 3. 谎称安全核验诱导用户输入手机号码 → 4. 静默开通运营商直接代计费并长期按月扣款

## 3. 一手通报与诱骗话术原话

> Next, the victim is taken to a geo-specific webpage where they are prompted to provide their phone number, allegedly for verification purposes.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

针对应用内嵌网页索取手机号进行“身份核验”的界面流程，端侧应校验域名归属并对运营商代计费（DCB）订阅页面弹出高危风险提示。

## 5. 一手核验信源

1. [Financially Motivated Mobile Scamware Exceeds 100M Installations - Zimperium](https://zimperium.com/blog/dark-herring-android-scamware-exceeds-100m-installations)
2. [Over 100 Million Android Users Installed 'Dark Herring' Scamware - SecurityWeek](https://www.securityweek.com/over-100-million-android-users-installed-dark-herring-scamware/)
