---
title: "[事件] 中文仿冒WinRAR官网下载页提供真假捆绑安装包释放多阶段木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "中文区/Windows"
date: "2026-01"
ui_self_check: "受害者在仿冒下载页，被真假捆绑的 `winrar-x64-713scp.zip` 诱导解压运行木马安装器，致系统探活与多阶段载荷落地。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 中文仿冒WinRAR官网下载页提供真假捆绑安装包释放多阶段木马

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒下载页，被真假捆绑的 `winrar-x64-713scp.zip` 诱导解压运行木马安装器，致系统探活与多阶段载荷落地。

## 1. 事件摘要与核心载体
Malwarebytes 2026 年 1 月披露针对中文用户的仿冒 WinRAR 下载站活动：提供高度逼真的官方版本号安装包 `winrar-x64-713scp.exe`，运行后后台释放真 WinRAR 掩护 UPX 多阶段木马驻留。

## 2. 端侧交互行为链（4 阶段）
1. 搜索进入高仿中文 WinRAR 下载页 → 2. 下载并解压 `winrar-x64-713scp.zip` → 3. 双击运行捆绑安装包 → 4. 前台正常安装真软件掩护后台木马探测系统并回连。

## 3. 权威披露原话与界面诱骗信号
> 页面具体逐字文案未披露（核心诱饵为高仿官方版本号安装包 `winrar-x64-713scp.exe`）。

## 4. 3B Agent 端侧防御与检测要点
常用装机软件务必从原厂官网或系统商店下载并校验官方数字签名。

## 5. 权威一手信源
- [Malwarebytes: Fake WinRAR Downloads Hide Malware Behind Real Installer](https://www.malwarebytes.com/blog/threat-intel/2026/01/fake-winrar-downloads-hide-malware-behind-a-real-installer)
