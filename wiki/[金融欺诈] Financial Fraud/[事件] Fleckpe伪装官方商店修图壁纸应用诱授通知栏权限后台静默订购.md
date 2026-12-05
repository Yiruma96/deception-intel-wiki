---
title: "[事件] Fleckpe伪装官方商店修图壁纸应用诱授通知栏权限后台静默订购"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "泰国/马来/印尼/波兰"
date: "2023-05"
ui_self_check: "受害者在Google Play下载的美颜相机与壁纸应用首次启动界面中，被真实滤镜功能掩护下的“通知访问权限（Notification Access）”弹窗诱导点击允许，致后台隐蔽WebView自动订购增值业务并截取通知栏验证码扣费。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Fleckpe伪装官方商店修图壁纸应用诱授通知栏权限后台静默订购

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google Play下载的美颜相机与壁纸应用首次启动界面中，被真实滤镜功能掩护下的“通知访问权限（Notification Access）”弹窗诱导点击允许，致后台隐蔽WebView自动订购增值业务并截取通知栏验证码扣费。

## 1. 事件摘要与核心载体
Kaspersky 披露 Google Play 上 11 款累计安装超 62 万次的 Fleckpe 订阅木马（伪装美颜瘦身相机与高清壁纸）：前台提供真实修图功能麻痹用户，首次运行诱导授予通知栏读取权限，后台通过不可见 WebView 打开运营商计费页并静默抓取通知栏确认码完成代计费扣款。

## 2. 端侧交互行为链（4 阶段）
1. 将混淆 Native 释放器嵌入真实滤镜壁纸应用上架 Google Play 获超 62 万次下载 → 2. 首次启动弹窗诱导授予通知访问权（Notification Access）并正常展示修图界面 → 3. 识别设备 MCC/MNC 在后台不可见 WebView 加载运营商增值业务计费页 → 4. 从系统通知栏静默截取订阅确认验证码自动填入完成扣费。

## 3. 权威披露原话与界面诱骗信号
> The Trojan opens the page in an invisible web browser and attempts to subscribe on the user's behalf. If this requires a confirmation code, the malware gets it from notifications.

## 4. 3B Agent 端侧防御与检测要点
端侧建立应用品类与权限语义一致性校验（修图壁纸应用索取 Notification Listener 直接判定越权），拦截离屏 WebView 访问运营商计费网关与通知栏截码并发行为。

## 5. 权威一手信源
- [Kaspersky Securelist: Fleckpe Trojan Subscribers on Google Play](https://securelist.com/fleckpe-a-new-family-of-trojan-subscribers-on-google-play/109643/)
