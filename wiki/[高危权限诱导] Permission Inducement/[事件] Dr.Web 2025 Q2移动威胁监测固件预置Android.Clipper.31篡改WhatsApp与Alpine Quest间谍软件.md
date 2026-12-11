---
title: "Dr.Web 2025 Q2 移动威胁监测：固件预置 Android.Clipper.31 篡改 WhatsApp 与 Alpine Quest 间谍软件"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A2", "A4"]
date: "2025-07-01"
source_vendor: "Doctor Web"
source_url: "https://news.drweb.com/show/?i=15026&lng=en&c=9"
hop: "Hop 241A-241B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A2", "A4", "Hop241"]
---

# Dr.Web 2025 Q2 移动威胁监测：固件预置 Android.Clipper.31 篡改 WhatsApp 与 Alpine Quest 间谍软件

> **平台**：Android ｜ **高危权限诱导子类**：`A2 / A4` ｜ **披露日期**：2025-07-01 ｜ **一手来源**：[Doctor Web's Q2 2025 virus activity review - Dr.Web](https://news.drweb.com/show/?i=15026&lng=en&c=9)（Doctor Web）

## 1. §0 诱骗环节与行为序列

Doctor Web 在 2025 Q2 披露了两类极具隐蔽性的供应链与木马化分发路径：其一，在多款安卓智能手机出厂固件中发现预置的 Android.Clipper.31，隐藏于被篡改的 WhatsApp 版本中，利用预置权限监听并静默替换加密钱包转账地址；其二，发现被二次打包植入 Alpine Quest 地图软件的 Android.Spy.1292.origin 间谍软件，借专业工具外壳诱骗目标安装并授权存储、位置与通讯录权限以窃取敏感文档与轨迹日志。

- **典型诱饵与交互链**：固件预置篡改版 WhatsApp 静默劫持剪贴板地址 + 木马化专业地图应用诱骗授予存储/定位权限窃取敏感文档。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 校验系统分区及常用即时通讯软件（如 WhatsApp）的官方签名一致性，拦截第三方二次打包的高危木马化 APK。 |
| **HSDR（运行时行为检测与阻断）** | 监控异常进程高频轮询并静默篡改剪贴板加密货币地址，以及非官方地图应用批量扫描外传聊天文档的行为。 |
| **page-tagger（界面/语义识别）** | 在用户从非官方渠道下载安装“破解/修改版”专业工具或通讯应用时，醒目提示签名不一致与二次打包风险。 |
| **3B Agent（端侧智能体研判与提示）** | 当剪贴板内容在粘贴前被后台进程静默改写为陌生链上地址时，立即拦截转账并提示排查剪贴板劫持木马。 |

## 3. 一手参考来源

- [Doctor Web's Q2 2025 virus activity review - Dr.Web](https://news.drweb.com/show/?i=15026&lng=en&c=9) — Doctor Web（2025-07-01）
