---
title: "[事件] 安卓免密增值扣费木马Toll Fraud诱导开启通知监听静默吞没运营商订阅确认短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-06"
hop: "Hop-85A"
ui_self_check: "受害者在壁纸修图工具首屏按提示开启通知使用权并同意切换移动数据网络后，运营商发来的增值业务扣费短信通知被后台瞬间静默清除。"
---

# [事件] 安卓免密增值扣费木马Toll Fraud诱导开启通知监听静默吞没运营商订阅确认短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者在壁纸修图工具首屏按提示开启通知使用权并同意切换移动数据网络后，运营商发来的增值业务扣费短信通知被后台瞬间静默清除。

## 1. 事件摘要与核心载体
微软威胁情报披露Android免密增值计费木马（Toll Fraud / WapDropper）伪装成修图与壁纸工具，首屏诱导用户授予NotificationListenerService通知访问权限并在Wi-Fi环境下弹窗诱导关闭无线网切回蜂窝移动网络，随后通过隐藏WebView自动点击运营商WAP订阅页，调用cancelNotification静默拦截并抹除扣费回执短信通知。

## 2. 端侧交互行为链（4 阶段）
1. 伪装壁纸与修图实用工具诱导用户下载并在首屏请求开启通知访问权限 → 2. 检测连接状态并诱导关闭Wi-Fi切换至运营商蜂窝移动数据网络完成网关鉴权 → 3. 后台不可见WebView自动加载增值计费页面注入脚本点击确认订阅或提取动态码 → 4. 调用NotificationListenerService的cancelNotification接口实时吞没扣费确认短信通知

## 3. 权威披露原话与界面诱骗信号
> Since API level 18, an application that extends the NotificationListenerService is authorized to suppress notifications triggered from other applications. This API subset is abused by malware developers to suppress service subscription notification messages posted by the default SMS application.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控非通信类工具应用同时申请NotificationListenerService、主动请求关闭Wi-Fi切换蜂窝网并调用cancelNotification清除短信通知的暗扣链路。

## 5. 权威一手信源
- [Toll fraud malware: How an Android application can drain your wallet](https://www.microsoft.com/en-us/security/blog/2022/06/30/toll-fraud-malware-how-an-android-application-can-drain-your-wallet/)
