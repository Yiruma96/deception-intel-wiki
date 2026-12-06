---
title: "[事件] ShadowVault弹出高仿macOS系统密码框窃取钥匙串与加密钱包"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2023-07"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] ShadowVault弹出高仿macOS系统密码框窃取钥匙串与加密钱包

## 0. §四.4 界面诱骗一句话自检

> 受害者运行伪装macOS程序后，在桌面弹出的高仿系统认证密码框中被“应用系统更改需鉴权”话术诱导输入开机登录密码，导致钥匙串与加密钱包资产被窃。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2023-07`
- **核心摘要**：在俄语地下论坛按月出租的ShadowVault专攻macOS，运行后在桌面弹出高仿系统认证密码框骗取开机密码，借此解锁本地钥匙串并批量窃取浏览器凭证、个人敏感数据及加密货币钱包助记词。

## 2. 端侧用户诱导行为链（四步法）

1. 诱导受害者运行伪装的macOS恶意程序 → 2. 桌面弹出高仿系统密码输入弹窗 → 3. 受害者误信系统鉴权输入本机登录密码 → 4. 窃密器解锁钥匙串并打包回传浏览器与钱包资产

## 3. 一手通报与诱骗话术原话

> macOS needs your password to apply system changes — please enter your login password.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

遇到非主动发起的系统密码弹窗务必先核对发起进程来源，切勿在不明应用触发的输入框中键入本机密码。

## 5. 一手核验信源

1. [ShadowVault Malware: Protect Your macOS Devices - Guardz](https://guardz.com/blog/guardz-uncovers-a-new-threat-targeting-macos-shadowvault/)
2. [The Mac Malware of 2023 - Objective-See](https://objective-see.org/blog/blog_0x77.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e|[sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e（CryptoDrainer仿苹果系统名com.apple.verified 36.4MB ARM64 Go实样：硬编码C2 138.124.118.69:8133+DrainEnabled与Keychain全量收割结构体）]]（`sha256:f0062f7e70e6` · 本地实样已落盘）
