---
title: "[事件] Tambir木马伪装土耳其免费IPTV电视直播应用诱导开启无障碍窃取银行验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "土耳其"
date: "2024-03"
hop: "Hop-71B"
ui_self_check: "受害者在伪装成免费IPTV电视直播软件的土耳其语启动引导界面，被正常加载电视频道需先开启系统无障碍服务与短信权限的虚假提示诱导完成授权，导致图标随即伪装成YouTube潜伏并在后台开启键盘记录与银行验证码窃取。"
---

# [事件] Tambir木马伪装土耳其免费IPTV电视直播应用诱导开启无障碍窃取银行验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成免费IPTV电视直播软件的土耳其语启动引导界面，被正常加载电视频道需先开启系统无障碍服务与短信权限的虚假提示诱导完成授权，导致图标随即伪装成YouTube潜伏并在后台开启键盘记录与银行验证码窃取。

## 1. 事件摘要与核心载体
卡巴斯基披露针对土耳其用户的Tambir间谍木马，不含直播功能却伪装免费IPTV应用诱导侧载。启动即以土耳其语全屏页逼迫开启无障碍与短信权限，获权后将桌面图标变脸为YouTube，执行键盘记录与网银双因素短信实时窃取。

## 2. 端侧交互行为链（4 阶段）
1. 以免费观看付费体育与电视频道为饵分发伪装土耳其IPTV播放器安装包 → 2. 启动后弹出土耳其语全屏引导框诱导用户开启无障碍服务与短信权限 → 3. 获权后拉取C2地址并将桌面图标与名称动态替换为YouTube隐藏踪迹 → 4. 激活全天候键盘记录与短信拦截模块窃取手机银行凭据及动态验证码

## 3. 权威披露原话与界面诱骗信号
> Upon starting, the application shows a screen that asks the user in Turkish to enable the accessibility service. Next, the application shapeshifts by changing its icon to that of YouTube.

## 4. 3B Agent 端侧防御与检测要点
影音直播应用申请无障碍服务与读取短信权限属典型越权特征，端侧智能体应重点拦截授权完成后动态切换activity-alias伪冒知名应用图标的变脸行为。

## 5. 权威一手信源
- [Android malware, Android malware and more Android malware (Tambir & Dwphon) | Kaspersky Securelist](https://securelist.com/crimeware-report-android-malware/112121/)
