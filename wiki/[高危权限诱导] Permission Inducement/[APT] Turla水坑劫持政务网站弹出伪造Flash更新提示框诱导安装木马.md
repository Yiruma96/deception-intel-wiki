---
title: "[APT] Turla水坑劫持政务网站弹出伪造Flash更新提示框诱导安装木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-62A"
region: "亚美尼亚及欧亚外交与政府机构"
date: "2020-03"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Turla水坑劫持政务网站弹出伪造Flash更新提示框诱导安装木马

## 0. §四.4 界面诱骗一句话自检

> 政府与外交机构访客浏览被植入水坑脚本的政务官网时，遭遇高仿Adobe Flash更新警告弹窗，被诱导手动下载并运行捆绑后门的恶意安装程序。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：亚美尼亚及欧亚外交与政府机构 ｜ **时间**：`2020-03`
- **核心摘要**：Turla入侵多处亚美尼亚政府及外交使领馆网站植入水坑脚本，对筛选出的高价值访客弹出高仿Adobe Flash更新警告框，诱骗用户手动下载并运行捆绑合法安装程序的恶意可执行文件以部署后门。

## 2. 端侧用户诱导行为链（四步法）

1. 入侵目标政府及外交官网植入访客指纹筛选脚本 → 2. 向特定高价值访客弹出伪造Adobe Flash更新提示框 → 3. 受害者点击更新下载并手动运行捆绑恶意安装包 → 4. 同时安装合法组件与NetFlash/PyFlash后门实现持久化

## 3. 一手通报与诱骗话术原话

> This iframe displays a fake Adobe Flash update warning to the user in order to trick them into downloading a malicious Flash installer.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全组件应直接拦截网页内嵌的伪造浏览器或插件更新弹窗下载行为，并要求所有软件升级仅通过系统内置受信任更新通道完成。

## 5. 一手核验信源

1. [ESET WeLiveSecurity: Tracking Turla: New backdoor delivered via Armenian watering holes](https://www.eset.com/blog/en/research/tracking-turla-new-backdoor-armenian-watering-holes/)
2. [ESET: Turla's watering hole campaign: An updated Firefox extension](https://www.eset.com/blog/en/research/turlas-watering-hole-campaign-updated-firefox-extension-abusing-instagram/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202603_SocGholish_FakeBrowserUpdate_AsyncScriptInject_JS_8f896f3f|Web 2026-03 SocGholish（首次入库家族）水坑假浏览器更新注入脚本（262 字节 var ndsx 动态 <script> 劫持链实样）]]（`8f896f3f0b5f` · `Web` · 本地实样已落盘）
- [[samples/[sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556|[sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）]]（`sha256:b8ee4556dc09` · 本地实样已落盘）
