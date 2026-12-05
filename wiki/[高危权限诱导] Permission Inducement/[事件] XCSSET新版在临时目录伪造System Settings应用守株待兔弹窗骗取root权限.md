---
title: "[事件] XCSSET新版在临时目录伪造System Settings应用守株待兔弹窗骗取root权限"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球macOS开发者"
date: "2025-09"
ui_self_check: "受害者在日常打开合法macOS“系统设置”时同步弹出的同名伪造`/tmp/System Settings.app`提权密码框与TCC授权界面，被寄生时机欺骗输入管理员密码导致植入LaunchDaemon持久化后门。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] XCSSET新版在临时目录伪造System Settings应用守株待兔弹窗骗取root权限

## 0. §四.4 界面诱骗一句话自检
> 受害者在日常打开合法macOS“系统设置”时同步弹出的同名伪造`/tmp/System Settings.app`提权密码框与TCC授权界面，被寄生时机欺骗输入管理员密码导致植入LaunchDaemon持久化后门。

## 1. 事件摘要与核心载体
微软威胁情报披露针对 Xcode 开发者的 XCSSET 最新演进变种（`Behavior:MacOS/XCSSET.BA`）：潜入终端后在 `/tmp` 动态生成同名伪造应用 `System Settings.app`，后台轮询等待用户主动打开真“系统设置”瞬间同步拉起伪造应用请求 `with administrator privileges`，使提权密码框在图标与时机上完美寄生，获权后写入 root 守护进程并窃密截屏。

## 2. 端侧交互行为链（4 阶段）
1. 开发者编译受污染 Xcode 工程触发隐藏脚本拉取编译态 AppleScript 模块 → 2. 在 `/tmp` 创建伪装 `System Settings.app` 并挂起等待合法系统设置启动 → 3. 趁用户操作真系统设置瞬间同步弹出同名管理员密码请求框骗取凭据 → 4. 写入 `/Library/LaunchDaemons` 持久化、关闭系统更新并执行截屏、剪贴板劫持与浏览器窃密。

## 3. 权威披露原话与界面诱骗信号
> It then creates a fake application named System Settings.app in the /tmp directory... waits for the legitimate System Settings application to get started, upon which it executes the fake application.

## 4. 3B Agent 端侧防御与检测要点
端侧严格校验发起管理员提权（AppleEvent `badm`）进程的真实路径与系统签名锚点，凡位于 `/tmp` 等可写目录却冒用系统核心应用名者立即阻断隔离。

## 5. 权威一手信源
- [Microsoft Security Blog: Analyzing the Latest Updates to XCSSET](https://www.microsoft.com/en-us/security/blog/2025/09/25/xcsset-evolves-again-analyzing-the-latest-updates-to-xcssets-inventory/)
