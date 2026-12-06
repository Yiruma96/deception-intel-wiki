---
title: "[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密"
category: APT攻击
tags: [APT攻击, DazzleSpy, 水坑攻击, macOS, 钥匙串窃取, 辅助功能, AVFoundation]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密

## 1. 威胁背景与活动脉络
DazzleSpy 是在 2021–2022 年亚洲多起水坑攻击中经由 Safari 浏览器漏洞链投递的原生 Objective-C macOS 全功能间谍木马，落盘后伪装成系统组件 `softwareupdate` 长期驻留，覆盖钥匙串转储、辅助功能监控、音视频监听、代理劫持与远程桌面控制。

## 2. 端侧检测切入点
- **SG + HSDR 联动**：非 `/usr/sbin/softwareupdate` 路径且无苹果官方签名的 `softwareupdate` 进程同时调用 `SecItemCopyMatching`（钥匙串遍历）、辅助功能 API 与 `LaunchAgents` 持久化。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] APT_DazzleSpy_SoftwareUpdate_f9ad42a9]] — 真实 Objective-See `DazzleSpy.zip` 实测原生 Mach-O 样本（`f9ad42a9bd9a`，223 KB），冒充苹果 `softwareupdate` 进程，链接 `AVFoundation`/`ApplicationServices`/`AppKit`，一次涵盖钥匙串遍历、辅助功能 API、浏览器窃密、代理劫持与 LaunchAgents 驻留五大能力面。
