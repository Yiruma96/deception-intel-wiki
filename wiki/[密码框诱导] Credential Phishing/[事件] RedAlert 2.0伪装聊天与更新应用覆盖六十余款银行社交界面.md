---
title: "[事件] RedAlert 2.0伪装聊天与更新应用覆盖六十余款银行社交界面"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58A"
region: "欧洲/全球"
date: "2017-09"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] RedAlert 2.0伪装聊天与更新应用覆盖六十余款银行社交界面

## 0. §四.4 界面诱骗一句话自检

> 受害者在第三方商店下载伪装成热门聊天软件或Flash更新的应用后，在打开银行与社交应用时被弹出的高仿登录覆盖层诱导重新输入账号密码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：欧洲/全球 ｜ **时间**：`2017-09`
- **核心摘要**：RedAlert 2.0通过第三方商店伪装成WhatsApp、Viber或Flash更新分发，当用户打开六十余款目标银行或社交应用时弹出高仿登录覆盖层窃密，并可拦截银行防欺诈核实来电。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装成热门聊天软件或Flash更新潜入第三方应用商店诱装 → 2. 申请窗口覆盖、短信读取与通话管理权限 → 3. 在目标银行或社交应用打开时弹出高仿登录覆盖层诱骗重新输入凭据 → 4. 拦截短信验证码并屏蔽银行风控部门的核实来电

## 3. 一手通报与诱骗话术原话

> Red Alert has the same capabilities as most other Android banking trojans such as the use of overlay attacks, SMS control and contact list harvesting.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

避免从第三方非官方商店下载通讯或系统更新应用，端侧应联合监控应用覆盖弹窗与异常拦截银行来电的高危权限组合。

## 5. 一手核验信源

1. [New Android trojan targeting over 60 banks and social apps - ThreatFabric](https://www.threatfabric.com/blogs/new_android_trojan_targeting_over_60_banks_and_social_apps)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Xavier_LollipopLauncher_TransparentOptIn_FPRBoundary_eed48f54|[sample] Android_Xavier_LollipopLauncher_TransparentOptIn_FPRBoundary_eed48f54（Xavier换皮桌面Lollipop Launcher：诚实FPR<1%边界对照实样——无障碍采用用户主动透明开关授权，真正风险源自内嵌广告SDK与动态载荷）]]（`sha256:eed48f54be37` · 本地实样已落盘）
