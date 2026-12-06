---
title: "[sample] MacStealer_CISRussianGeofence_63f6dcab（Base64+Gzip静态解码铁证：读HIToolbox.plist俄语键盘实现独联体地理围栏）"
category: 密码框诱导
platform: macOS
family: MacStealer-CISGeofence
sha256: 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f
archive_sha256: cdacd7ce5b77bb14639f154ae7a73502e8c6272c20b40ee63154633fd4dece87
first_seen: 2025-2026
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip"
attack_surface: ["macos_script_loader", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["clickfix_terminal_paste_delivery"]
evasion_techniques: ["base64_gzip_heredoc_wrapper", "hitoolbox_russian_keyboard_cis_geofence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-CISGeofence]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_CISRussianGeofence_63f6dcab（Base64+Gzip静态解码铁证：读HIToolbox.plist俄语键盘实现独联体地理围栏）

> **一句话核心结论**：1,305 字节 Base64+Gzip 封装 Zsh 加载器（`PAYLOAD_d984d529`），静态解码后露出独联体规避铁证注释 `# Debug loader — detect CIS and block with telemetry`，通过读取 `com.apple.HIToolbox.plist` 的 `AppleEnabledInputSources` 检出俄语键盘即自动阻断执行并上报遥测。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f` |
| 威胁家族 / 平台 / 日期 | **MacStealer-CISGeofence** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始文件名 / 体积 | `63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh` / `1,305` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `b64_gzip_loader` |
| 本地样本实体路径 | [63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **独联体规避（CIS Geofencing）实证**：解码脚本先读取用户偏好设置 `~/Library/Preferences/com.apple.HIToolbox.plist` 检查是否启用 `russian` 输入法，若命中则置 `IS_CIS="true"` 退出感染链，揭示俄语系 MaaS 团伙在 2026 年的规避习惯与沙箱逃逸机理（在含俄语环境的沙箱中自动休眠）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_script_loader`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_terminal_paste_delivery`
- **对抗规避手法（`evasion_techniques`）**：`base64_gzip_heredoc_wrapper`, `hitoolbox_russian_keyboard_cis_geofence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
