---
title: "[APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案"
category: APT攻击
tags:
  - APT
  - Windshift
  - WindTape
  - macOS
  - CustomURLScheme
  - DeveloperID
---

# [APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案

## 事件概述

Windshift（中东政府/高价值人物定向间谍组织）在针对 macOS 目标的鱼叉行动中，长期结合**有效 Apple Developer ID 签名应用**与 **Safari 自动解压 ZIP + 自定义 URL Scheme（`CFBundleURLSchemes`）触发**技巧：诱导受害者点击钓鱼链接后自动下载解压 `.app`，随即通过网页跳转拉起自定义协议唤醒未曾主动双击的恶意载荷（WindTail / WindTape），规避传统下载执行路径并静默窃密监控。

## 实测在野样本逆向剖析（直接挂载）

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Windshift_WindTapeSigned_7677fa6c|[sample] APT_Windshift_WindTapeSigned_7677fa6c（Windshift APT有效签名WindTape/lsd.app：Developer ID Caren Van+自定义URL协议绕过交互驻留）]]（`sha256:7677fa6c8c07` · 本地实样已落盘）
