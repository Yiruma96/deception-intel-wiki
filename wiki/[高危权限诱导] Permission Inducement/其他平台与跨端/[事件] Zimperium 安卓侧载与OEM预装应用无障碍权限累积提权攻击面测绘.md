---
title: "Zimperium 安卓侧载与 OEM 预装应用无障碍权限累积提权攻击面测绘"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A2"]
date: "2025-06-04"
source_vendor: "Zimperium zLabs"
source_url: "https://zimperium.com/blog/privilege-escalation-preventing-mobile-apps-from-taking-over-on-android"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A2", "Hop239"]
---

# Zimperium 安卓侧载与 OEM 预装应用无障碍权限累积提权攻击面测绘

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A2` ｜ **披露日期**：2025-06-04 ｜ **一手来源**：[Privilege Escalation: Preventing Mobile Apps From Taking Over on Android](https://zimperium.com/blog/privilege-escalation-preventing-mobile-apps-from-taking-over-on-android)（Zimperium zLabs）

## 1. §0 诱骗环节与行为序列

报告系统剖析了侧载应用与部分 OEM 预装应用如何通过渐进式权限诱导累积高危能力：攻击者先以极简正常权限上架或分发加载器规避首检，再通过多步引导话术诱导用户放开“受限设置”并授予无障碍服务权限，一旦获权即自动模拟点击自授短信、悬浮窗与安装未知应用权限，将普通应用升级为设备级控制面。

- **典型诱饵与交互链**：首装低权限伪装 -> 引导解除受限设置并开启无障碍 -> 后台自动模拟点击链式自授 SMS/Overlay/未知来源安装权限。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 检测多阶段 Dropper 动态加载 DEX 及在清单中结合 QUERY_ALL_PACKAGES 与无障碍服务的提权潜质。 |
| **HSDR（运行时行为检测与阻断）** | 识别无障碍服务针对系统设置（com.android.settings）与权限控制器（PermissionController）执行自动点击授权的链式提权行为。 |
| **page-tagger（界面/语义识别）** | 标记伪装系统更新或安全校验的受限设置图文引导页，提前打断用户进入设置放行开关的操作链。 |
| **3B Agent（端侧智能体研判与提示）** | 追踪单应用权限集合的异常跃迁曲线，发现从低权限短时间内连续获取无障碍与多项敏感权限时立即介入。 |

## 3. 一手参考来源

- [Privilege Escalation: Preventing Mobile Apps From Taking Over on Android](https://zimperium.com/blog/privilege-escalation-preventing-mobile-apps-from-taking-over-on-android) — Zimperium zLabs（2025-06-04）
