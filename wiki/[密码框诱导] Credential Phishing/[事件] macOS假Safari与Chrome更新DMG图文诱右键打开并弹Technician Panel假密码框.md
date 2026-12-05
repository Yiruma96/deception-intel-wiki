---
title: "[事件] macOS假Safari与Chrome更新DMG图文诱右键打开并弹Technician Panel假密码框"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/macOS"
date: "2025-07"
ui_self_check: "受害者在 DMG 挂载界面，被右键 \"Open\" 图文与假 \"Technician Panel\" 诱导绕过 Gatekeeper 并输密码，致 Odyssey 窃密驻留。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] macOS假Safari与Chrome更新DMG图文诱右键打开并弹Technician Panel假密码框

## 0. §四.4 界面诱骗一句话自检
> 受害者在 DMG 挂载界面，被右键 "Open" 图文与假 "Technician Panel" 诱导绕过 Gatekeeper 并输密码，致 Odyssey 窃密驻留。

## 1. 事件摘要与核心载体
Jamf 披露 Odyssey 窃密木马标准界面诱骗链：挂载假浏览器更新 DMG 后借背景图指引用户右键点击 "Open" 绕过 Gatekeeper，随后弹出 SwiftUI 伪装窗或 AppleScript 假密码框窃取开机密码并写 LaunchDaemon。

## 2. 端侧交互行为链（4 阶段）
1. 下载并挂载假更新 DMG 镜像 → 2. 按背景图文指引右键选择 "Open" 放行 → 3. 弹出 "Technician Panel" / 假系统密码框骗取登录口令 → 4. 窃取钥匙串并植入持久化驻留。

## 3. 权威披露原话与界面诱骗信号
> Technician Panel

## 4. 3B Agent 端侧防御与检测要点
端侧阻断非公证应用通过 AppleScript/自绘窗索要管理员开机密码并监测 `dscl` 校验调用。

## 5. 权威一手信源
- [Jamf Threat Labs: Uncovering New Insights on Odyssey Infostealer](https://www.jamf.com/blog/signed-and-stealing-uncovering-new-insights-on-odyssey-infostealer/)
