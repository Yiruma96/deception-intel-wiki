---
title: "[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球macOS创作者与办公人群"
date: "2024-08"
ui_self_check: "受害者在Google搜索点击赞助商链接进入的高仿Loom录屏软件下载页及运行后的密码弹窗界面，被官方外观与系统授权提示欺骗，下载运行伪装安装包并输入Mac密码遭AMOS变种窃密。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google搜索点击赞助商链接进入的高仿Loom录屏软件下载页及运行后的密码弹窗界面，被官方外观与系统授权提示欺骗，下载运行伪装安装包并输入Mac密码遭AMOS变种窃密。

## 1. 事件摘要与核心载体
MacPaw Moonlock Lab 披露关联 Crazy Evil 团伙的仿冒 Loom 恶意广告行动：购买 Google 赞助商链接冒充热门办公录屏软件 Loom 官网，经多跳重定向规避扫描后下发伪装安装包（`process_l00m.php`），实为 Atomic macOS Stealer（AMOS）变种，诱导输入系统密码后打包窃取钥匙串凭据、浏览器数据与加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 在 Google 搜索投放高度逼真的热门办公录屏工具 Loom 赞助商广告链接 → 2. 点击后经多层动态重定向跳往高仿 Loom 官网下载伪装 DMG 安装包 → 3. 启动伪装程序弹出系统密码输入框诱骗用户输入开机密码 → 4. AMOS 变种导出钥匙串凭据、浏览器 Cookie 与本地钱包文件回传 C2。

## 3. 权威披露原话与界面诱骗信号
> At Moonlock Lab, we've recently uncovered a sophisticated and alarming threat spreading through Google-sponsored URLs. The threat, a stealer malware targeting macOS, poses as the popular application Loom.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器追踪搜索广告多跳重定向链条，阻断从陌生 PHP 接口下发的未公证 macOS 应用调用密码弹窗与批量读取浏览器/钥匙串目录。

## 5. 权威一手信源
- [Moonlock Lab: macOS Stealer Posing as Loom via Google Ads](https://moonlock.com/loom-macos-stealer)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_AmosStealer_Installer_Gofile_RemoteBg_DMG_5e434627|macOS AmosStealer installer.dmg（2.66MB 滥用 gofile[.]io 外链加载伪装背景图实样）]]（`5e4346270c59`，`macOS`，永久落盘验证）
