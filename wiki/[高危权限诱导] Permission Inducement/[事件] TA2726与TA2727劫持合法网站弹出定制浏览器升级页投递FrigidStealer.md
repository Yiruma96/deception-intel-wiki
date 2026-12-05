---
title: "[事件] TA2726与TA2727劫持合法网站弹出定制浏览器升级页投递FrigidStealer"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "英法及欧美跨平台终端"
date: "2025-02"
ui_self_check: "受害者在访问被黑合法网站弹出的全屏Chrome、Edge或Safari过期警告界面，被“需点击Update更新浏览器并右键Open打开”图文话术欺骗，挂载DMG运行假更新器并在“Safari Updater”弹窗输入开机密码。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] TA2726与TA2727劫持合法网站弹出定制浏览器升级页投递FrigidStealer

## 0. §四.4 界面诱骗一句话自检
> 受害者在访问被黑合法网站弹出的全屏Chrome、Edge或Safari过期警告界面，被“需点击Update更新浏览器并右键Open打开”图文话术欺骗，挂载DMG运行假更新器并在“Safari Updater”弹窗输入开机密码。

## 1. 事件摘要与核心载体
Proofpoint 披露网页注入分发集群 TA2726 与 TA2727：在被黑合法网站按访客 OS 动态渲染逼真的浏览器升级横幅与分步安装指引，Windows 端投递 MSI 侧加载 DeerStealer/Lumma，macOS 端下发 DMG 诱导右键绕过 Gatekeeper 并在伪造“Safari Updater”密码框骗取开机密码植入新型 FrigidStealer。

## 2. 端侧交互行为链（4 阶段）
1. 访问日常信任的被黑合法网站触发注入脚本并经 TDS 按系统分流 → 2. 全屏覆写为匹配当前浏览器的 Chrome/Edge/Safari 升级提示页与安装图文 → 3. Windows 运行伪装 MSI，macOS 挂载 DMG 右键打开并在假“Safari Updater”框输密码 → 4. 部署 DeerStealer 或 Go/Wails 编写的 FrigidStealer 搜刮浏览器、备忘录与钱包。

## 3. 权威披露原话与界面诱骗信号
> Proofpoint identified a new MacOS malware delivered via web inject campaigns that our researchers called FrigidStealer.

## 4. 3B Agent 端侧防御与检测要点
现代浏览器均为后台自动静默升级，端侧拦截任何网页全屏提示“下载 MSI/DMG 更新浏览器”的行为，阻断未公证 Wails 应用调用 AppleScript 索取密码。

## 5. 权威一手信源
- [Proofpoint: TA2726, TA2727 and New Mac Malware FrigidStealer](https://www.proofpoint.com/us/blog/threat-insight/update-fake-updates-two-new-actors-and-new-mac-malware)
