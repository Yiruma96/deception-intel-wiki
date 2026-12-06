---
title: "[事件] macOS Sequoia封堵Control加右键打开快捷绕过后假安装器全面换装隐私设置Open Anyway图示案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-90A"
ui_self_check: "受害者在macOS Sequoia及后续系统挂载伪装软件磁盘映像时，窗口背景不再展示旧版右键点击打开图示，而是精确绘制前往系统设置隐私与安全性面板点击仍要打开（Open Anyway）的分步截图。"
---

# [事件] macOS Sequoia封堵Control加右键打开快捷绕过后假安装器全面换装隐私设置Open Anyway图示案

## 0. §四.4 界面诱骗一句话自检
> 受害者在macOS Sequoia及后续系统挂载伪装软件磁盘映像时，窗口背景不再展示旧版右键点击打开图示，而是精确绘制前往系统设置隐私与安全性面板点击仍要打开（Open Anyway）的分步截图。

## 1. 事件摘要与核心载体
随着苹果自macOS Sequoia起正式废除沿用多年的“按住Control点击未公证应用选择打开”直接绕过Gatekeeper快捷方式，强制要求用户必须进入“系统设置 → 隐私与安全性”底部手动点击“仍要打开（Open Anyway）”并二次验证密码/触控ID；黑产窃密团伙同步迭代恶意DMG磁盘映像自定义背景图与网页安装浮窗，像素级绘制新版设置路径截图手把手诱导受害者手动放行。

## 2. 端侧交互行为链（4 阶段）
1. 搜索推广或钓鱼站分发针对macOS Sequoia及新版系统定制的无公证伪装磁盘映像 → 2. 用户初次双击触发Gatekeeper未验证阻断弹窗且旧版右键菜单打开绕过已失效 → 3. 磁盘映像背景板展示高清分步箭头指引用户打开系统设置进入隐私与安全性面板底部 → 4. 诱导用户点击“Open Anyway（仍要打开）”并通过Touch ID或开机密码放行窃密木马执行

## 3. 权威披露原话与界面诱骗信号
> Since macOS Sequoia, Control-clicking a blocked app and choosing Open no longer bypasses Gatekeeper; users must go to System Settings > Privacy & Security and click Open Anyway, and fake installers now show a picture of exactly those steps.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger直接对磁盘映像背景图开展OCR与视觉模板识别，凡检测到内含“Privacy & Security / Open Anyway / 仍要打开”绕过教程的DMG卷立即在挂载阶段触发高危阻断。

## 5. 权威一手信源
- [macOS Sequoia Gatekeeper Changes and Fake Installer Open Anyway Step-by-Step Lures](https://mlq.ai/academy/cybersecurity-tips/how-to-check-for-malware-on-mac/)
