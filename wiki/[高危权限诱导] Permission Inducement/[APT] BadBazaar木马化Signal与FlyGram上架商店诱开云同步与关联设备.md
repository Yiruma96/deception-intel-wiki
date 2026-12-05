---
title: "[APT] BadBazaar木马化Signal与FlyGram上架商店诱开云同步与关联设备"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-52B"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "全球定向目标群体"
date: "2023-08"
ui_self_check: "受害者在Google Play或三星商店下载的Signal Plus Messenger与FlyGram界面中，被“多语言增强版Cloud Sync云端备份开关”及正常登录界面诱导，主动开启云同步或触发静默关联设备致加密通信失窃。"
tags:
  - "Hop-52B"
  - "APT"
  - "UI诱骗合标"
---

# [APT] BadBazaar木马化Signal与FlyGram上架商店诱开云同步与关联设备

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google Play或三星商店下载的Signal Plus Messenger与FlyGram界面中，被“多语言增强版Cloud Sync云端备份开关”及正常登录界面诱导，主动开启云同步或触发静默关联设备致加密通信失窃。

## 1. 事件摘要与核心载体
ESET 披露 GREF APT 组织将植入 BadBazaar 的 Signal Plus Messenger 与 FlyGram 打入 Google Play 与三星商店：保留真实聊天界面麻痹用户，FlyGram 新增自定义“Cloud Sync”开关诱导 1.39 万名用户上传聊天备份，Signal Plus 则滥用 `sgnl://linkdevice` 静默将手机绑定至攻击者桌面端。

## 2. 端侧交互行为链（4 阶段）
1. 将重打包的 Signal Plus 与 FlyGram 上架官方商店并在社群以增强版引流安装 → 2. 展示真实注册登录界面并请求通讯录、通话记录与定位权限 → 3. FlyGram 弹出自定义 Cloud Sync 备份开关诱导开启，Signal Plus 劫持关联设备 UI 流程 → 4. 直传备份或免扫码触发设备绑定实时镜像窃听加密消息。

## 3. 权威披露原话与界面诱骗信号
> On top of its legitimate Telegram functionality, FlyGram developers implemented a Cloud Sync feature that allows the users to back up and restore Telegram contacts, profile pictures, groups, channels, etc.

## 4. 3B Agent 端侧防御与检测要点
端侧校验高敏加密通讯应用官方包名与签名指纹，监测 UI 树层非官方备份登录框及未经过相机扫码却直接触发 `sgnl://linkdevice` 绑定的异常流转。

## 5. 权威一手信源
- [ESET Research: BadBazaar Trojanized Signal and Telegram Apps](https://www.welivesecurity.com/en/eset-research/badbazaar-espionage-tool-targets-android-users-trojanized-signal-telegram-apps/)
