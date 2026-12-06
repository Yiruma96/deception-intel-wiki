---
title: "[sample] MacSync_AppKitAppleScriptObjC_d8ecaaa0（87.5KB AppleScriptObjC直调AppKit框架原生绘图密码框+seohumanoid.com外传）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216
archive_sha256: 0550fdb9e6ba8f670a30306494dd347faf38d9790c911c55b7ce0919921b542d
first_seen: 2025-2026
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip"
attack_surface: ["macos_appkit_native_fake_pwd_dialog", "macos_keychain_theft", "macos_browser_credential_theft"]
coercion_mechanisms: ["appkit_native_password_window_mimicry"]
evasion_techniques: ["applescript_objc_appkit_bridge", "b64_gzip_subpayload", "osalogging_zip_staging"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacSync_AppKitAppleScriptObjC_d8ecaaa0（87.5KB AppleScriptObjC直调AppKit框架原生绘图密码框+seohumanoid.com外传）

> **一句话核心结论**：87.5 KB 深度演进的 MacSync 载荷，通过 `use framework "Foundation"` 与 `use framework "AppKit"` 从 AppleScript 直接桥接原生 Cocoa/AppKit 控件绘制高仿系统密码弹窗（绕过传统 `display dialog` 关键字监测），并将 `/tmp/osalogging.zip` 回传至 `seohumanoid[.]com/gate`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216` |
| 威胁家族 / 平台 | **MacSync** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内文件名 / 体积 | `d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.applescript` / `87,485` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, b64_gzip_loader, browser_or_wallet_theft, keychain_theft, macsync_osalogging_template, osascript, remote_stage_fetch` |
| 本地样本实体路径 | [d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **AppleScriptObjC 直调原生 AppKit**：头部显式引入 `use AppleScript version "2.4"`、`use framework "Foundation"` 与 `use framework "AppKit"`，相比传统 `display dialog` 具有更高视觉拟真度并规避纯 `display dialog` 文本规则。
- **完整管道回传与事件埋点**：同时命中 `macsync_osalogging_template`、`keychain_theft`、`browser_or_wallet_theft`、`app_data_harvest` 与 `b64_gzip_loader`，硬编码上报端点 `hxxp://seohumanoid[.]com/gate` 与遥测接口 `/pipeline/event`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | AppleScriptObjC 脚本桥接 `AppKit` + `osalogging.zip` + 钥匙串/浏览器收割特征 | **直接命中** |
| `HSDR` | 监测 `osascript` 加载 `AppKit` 窗口收集密码并打包 `/tmp/osalogging.zip` 外传 | **直接命中** |
| `page-tagger` / `3B-Agent` | 弹窗属主为 `osascript` 且自称系统认证，结合视觉与进程归属秒级拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_appkit_native_fake_pwd_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`appkit_native_password_window_mimicry`
- **对抗规避手法（`evasion_techniques`）**：`applescript_objc_appkit_bridge`, `b64_gzip_subpayload`, `osalogging_zip_staging`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
