---
title: "[事件] OSX-Bundlore借免费软件与假更新DMG图示诱导安装劫持组件"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2020-11"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] OSX-Bundlore借免费软件与假更新DMG图示诱导安装劫持组件

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒免费软件与假更新下载页获取DMG镜像后，被镜像内图形化步骤指引诱导手动放行未公证安装器，植入持久化浏览器劫持组件。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2020-11`
- **核心摘要**：OSX/Bundlore通过仿冒免费Office或Flash更新下载页诱骗用户获取DMG，挂载后以图形步骤引导用户手动绕过Gatekeeper与公证校验，进而在后台植入持久化广告与浏览器劫持组件。

## 2. 端侧用户诱导行为链（四步法）

1. 访问免费软件或假更新站点下载DMG → 2. 挂载镜像看到图形化绕过校验步骤指引 → 3. 按提示放行未公证安装器并授予执行权限 → 4. 释放隐蔽载荷劫持浏览器搜索并注入广告

## 3. 一手通报与诱骗话术原话

> Download the required files and follow the on-screen steps to bypass macOS security checks.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅从官方渠道或Mac App Store获取软件，凡在DMG界面教导用户手动绕过系统安全拦截的安装包一律中止。

## 5. 一手核验信源

1. [Resourceful macOS Malware Hides in Named Fork - SentinelLabs](https://www.sentinelone.com/labs/resourceful-macos-malware-hides-in-named-fork/)
2. [Apple Approved Malware - Objective-See](https://objective-see.org/blog/blog_0x4E.html)
