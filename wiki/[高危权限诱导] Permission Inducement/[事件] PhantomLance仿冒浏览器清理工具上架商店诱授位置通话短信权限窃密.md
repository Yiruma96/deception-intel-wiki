---
title: "[事件] PhantomLance仿冒浏览器清理工具上架商店诱授位置通话短信权限窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "东南亚"
date: "2023-05"
ui_self_check: "受害者在应用商店被“浏览器清理/实用工具”界面诱导安装并授予位置、通话记录、通讯录及短信权限窃密。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] PhantomLance仿冒浏览器清理工具上架商店诱授位置通话短信权限窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在应用商店被“浏览器清理/实用工具”界面诱导安装并授予位置、通话记录、通讯录及短信权限窃密。

## 1. 事件摘要与核心载体
卡巴斯基披露与 OceanLotus 关联的 PhantomLance 长期以“浏览器清理/系统优化”伪装上架官方商店，诱骗用户下载并授予敏感隐私权限后动态拉取远端载荷窃取信息。

## 2. 端侧交互行为链（4 阶段）
1. 伪装实用清理工具上架应用商店 → 2. 界面诱导用户下载并授予位置/通话/短信权限 → 3. 动态从控制端加载二阶段窃密载荷 → 4. 长期窃取通讯录与设备情报回传。

## 3. 权威披露原话与界面诱骗信号
> The latest example of spyware in Google Play disguised as a browser cleaner.

## 4. 3B Agent 端侧防御与检测要点
清理优化类工具绝不需要读取通话记录与短信权限，端侧对过度索权的清理应用实施权限剥离或拦截。

## 5. 权威一手信源
- [Kaspersky Securelist: PhantomLance Mobile Spyware](https://securelist.com/apt-phantomlance/96772/)
