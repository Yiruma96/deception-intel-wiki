---
title: "[事件] Harly木马伪装百九十款Play商店工具前台掩护隐蔽窗口自动订购扣费"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "泰国/东南亚/全球"
date: "2022-09"
ui_self_check: "受害者在Google Play下载的手电筒或美化工具正常交互界面中，被常规功能麻痹并授予基础通信权限，后台隐蔽窗口注入JS脚本自动填手机号、截取验证短信或静默拨号完成高额增值业务订阅。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Harly木马伪装百九十款Play商店工具前台掩护隐蔽窗口自动订购扣费

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google Play下载的手电筒或美化工具正常交互界面中，被常规功能麻痹并授予基础通信权限，后台隐蔽窗口注入JS脚本自动填手机号、截取验证短信或静默拨号完成高额增值业务订阅。

## 1. 事件摘要与核心载体
Kaspersky 披露潜伏 Google Play 超 190 款应用、累计下载逾 480 万次的订阅木马家族 Harly：重打包正规手电筒与壁纸工具保留真实前台功能，后台切至移动数据并在不可见 WebView 窗口打开增值计费页，注入 JS 自动填手机号点击确认，并自动截填短信或拨打确认电话完成扣费。

## 2. 端侧交互行为链（4 阶段）
1. 重打包正规手电筒/壁纸应用植入加密 SDK 上架 Google Play 骗取逾 480 万次下载 → 2. 前台展示真实照明美化功能麻痹用户，后台校验 MNC 强制切换蜂窝数据网 → 3. 在不可见隐藏 WebView 中加载运营商计费页并注入 JS 自动填号点击订购 → 4. 自动截取短信验证码或静默发起语音确认通话完成隐蔽扣费。

## 3. 权威披露原话与界面诱骗信号
> The Jocker family and the recently discovered Harly family are just two examples of subscription Trojans on Google Play.

## 4. 3B Agent 端侧防御与检测要点
端侧监控工具类应用在无用户前台浏览动作时强制切换蜂窝数据连接、创建不可见 WebView 注入自动点击脚本及静默读取短信/发起确认通话的异常行为。

## 5. 权威一手信源
- [Kaspersky Securelist: Trojan Subscribers Harly & Fleckpe on Google Play](https://securelist.com/fleckpe-a-new-family-of-trojan-subscribers-on-google-play/109643/)
