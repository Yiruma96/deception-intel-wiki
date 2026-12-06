---
title: "[事件] OSX-CrescentCore借假Flash安装DMG与权限弹窗投放恶意扩展"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2019-06"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] OSX-CrescentCore借假Flash安装DMG与权限弹窗投放恶意扩展

## 0. §四.4 界面诱骗一句话自检

> 受害者在闪烁假Adobe Flash紧急更新页下载挂载DMG并双击假Player应用后，被osascript系统管理员密码弹窗诱导授权提权，植入恶意Safari扩展与流氓清理软件。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2019-06`
- **核心摘要**：OSX/CrescentCore经搜索引擎劫持或盗版漫画站跳转至闪烁假Flash更新警告页，诱导挂载DMG运行假Player应用，绕过虚拟机与杀软检测后调用管理员权限弹窗驻留系统，进而安装恶意Safari扩展或流氓清理软件。

## 2. 端侧用户诱导行为链（四步法）

1. 搜索或盗版站跳转至假Adobe Flash紧急更新页 → 2. 下载挂载DMG并双击带有Flash图标的恶意应用 → 3. 检测无杀软环境后弹出系统管理员提权输入框 → 4. 写入自启项并静默安装恶意浏览器扩展或恐吓软件

## 3. 一手通报与诱骗话术原话

> Your Adobe Flash Player is outdated — download and run Player.dmg to update now.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

拦截网页闪烁的插件更新诱导，对非官方站点下载且运行后立即索要管理员密码的DMG程序坚决拒绝授权。

## 5. 一手核验信源

1. [OSX/CrescentCore: Mac malware designed to evade antivirus - Intego](https://www.intego.com/mac-security-blog/osx-crescentcore-mac-malware-designed-to-evade-antivirus/)
2. [TAU Threat Intelligence Notification: CrescentCore (macOS) - VMware Carbon Black](https://blogs.vmware.com/security/2019/12/threat-analysis-unit-tau-threat-intelligence-notification-crescentcore-macos.html)
