---
title: "[事件] OSX-Shlayer借假Flash更新页与DMG向导诱导绕过Gatekeeper"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2018-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] OSX-Shlayer借假Flash更新页与DMG向导诱导绕过Gatekeeper

## 0. §四.4 界面诱骗一句话自检

> 受害者在盗版或劫持网页的定制假Adobe Flash更新弹窗与DMG图示界面中，被“右键打开安装”步骤诱导手动绕过macOS Gatekeeper执行恶意脚本。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2018-02`
- **核心摘要**：OSX/Shlayer常借盗版或被劫持网页按浏览器定制假Adobe Flash更新弹窗，诱导下载挂载DMG镜像并按图示右键打开安装器以绕过Gatekeeper，随后执行后台脚本投放多类广告与劫持木马。

## 2. 端侧用户诱导行为链（四步法）

1. 浏览盗版或劫持页触发定制假Flash更新提示 → 2. 下载并挂载伪装Flash的DMG镜像 → 3. 轻信安装图示右键打开绕过Gatekeeper → 4. 后台脚本静默拉取并安装广告及劫持载荷

## 3. 一手通报与诱骗话术原话

> Adobe Flash Player is out of date — click to download and right-click Open to install.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿从第三方网页下载Flash更新，更不要按DMG背景图示右键强行绕过Gatekeeper运行未公证程序。

## 5. 一手核验信源

1. [OSX/Shlayer: New Mac malware comes out of its shell - Intego](https://www.intego.com/mac-security-blog/osxshlayer-new-mac-malware-comes-out-of-its-shell/)
2. [Shlayer Trojan attacks one in ten macOS users - Securelist](https://securelist.com/shlayer-for-macos/95724/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Shlayer_ClassicGatekeeperBypass_DMG_70c6f9da|[sample] macOS_Shlayer_ClassicGatekeeperBypass_DMG_70c6f9da（OSX.Shlayer经典Gatekeeper绕过DMG实样：361KB假更新磁盘映像借自定义图示引导右键打开执行隐藏脚本）]]（`sha256:70c6f9da0504` · 本地实样已落盘）
