---
title: "[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
tags: ["密码框诱导", "macOS", "XCSSET", "Xcode供应链", "shc编译", "浏览器凭据窃取", "在野样本"]
family: "XCSSET"
platform: "macOS"
---

# [事件] XCSSET 借 Xcode 工程供应链感染并经 shc 编译 Mach-O 与 Safari 机制窃取 macOS 浏览器凭证案

## 1. 事件概要
XCSSET 是长期面向 macOS 开发者生态定向投毒的高危窃密家族，常寄生于被篡改的开源 Xcode 项目构建规则中，利用 `shc` 编译器将恶意 Shell 逻辑封装为 `x86_64` 原生 Mach-O 二进制，并在受害者设备上绕过浏览器会话隔离窃取 Safari/Chrome 凭据、Cookie、加密货币钱包与即时通讯数据。

## 2. 端侧检测关注点
除监控异常工程构建触发的外部子进程外，端侧静态与行为引擎需对无正规 Apple 开发者签名且携带 `shc` 运行时特征字符串的 Mach-O 产物保持高敏审计，阻断其向浏览器配置目录与钥匙串发起非授权读取。

### 实测在野样本逆向剖析（直接挂载）
- [XCSSET (`ba14cfe1`) — shc编译器封装x86_64无签名Mach-O外壳与Xcode供应链浏览器窃密实测逆向](samples/[sample]%20XCSSET_shc_MachO_ba14cfe1.md)
- [[[sample] XCSSET_XcodeHackBrowserData_12ea52c4]] — 真实 Objective-See `XCSSET.zip` 双代实测包（`XCSSET.A` 伪造 `Xcode.app` 置 `LSUIElement=True` 与编译态 `main.scpt`；`XCSSET.B` 直接内嵌 Universal Fat 开源工具 `HackBrowserData` `12ea52c4089d`），通过感染开发者 Xcode 工程供应链窃取浏览器密码、Cookie、钥匙串与音视频数据。
