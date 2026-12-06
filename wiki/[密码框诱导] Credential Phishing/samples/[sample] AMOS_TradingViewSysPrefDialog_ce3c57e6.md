---
title: "[sample] AMOS_TradingViewSysPrefDialog_ce3c57e6（实测二进制直出Trading View假System Preferences密码弹窗AppleScript全文）"
category: 密码框诱导
platform: macOS
family: AtomicStealer
sha256: ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a
archive_sha256: 957a4433d057ddfac7861e2fdedde7bcffdc8e2d887720528ce6bf8a1c0a644d
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AtomicStealer.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AtomicStealer.zip"
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_browser_credential_theft"]
coercion_mechanisms: ["fake_tradingview_app_lure", "fake_system_preferences_icon_pwd_dialog", "live_dscl_password_verification"]
evasion_techniques: ["universal_fat_adhoc_huy", "osascript_hidden_answer_loop"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AtomicStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] AMOS_TradingViewSysPrefDialog_ce3c57e6（实测二进制直出Trading View假System Preferences密码弹窗AppleScript全文）

> **一句话核心结论**：真实 Objective-See `AtomicStealer.zip` 实测二进制（`Trading View`，`ce3c57e6c025`），静态直接提取出完整伪造 AppleScript 弹窗原文 `display dialog "macOS needs to access System settings..." with title "System Preferences" with icon file "System:Library:CoreServices:..."`，叠加 `dscl` 验密、钥匙串与钱包收割六大特征。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a` |
| 归档包 SHA-256 / 体积 | `957a4433d057ddfac7861e2fdedde7bcffdc8e2d887720528ce6bf8a1c0a644d` / `10,231,087` 字节（含 `5` 项） |
| 威胁家族 / 平台 / 来源池 | **AtomicStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内核心路径 | `AtomicStealer/Trading View` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=huy-55554944ea13e6c02eaf3a6ca71dc5742a9f368b`) |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft, dscl_pwd_verify, keychain_theft, osascript, osascript_hidden_pwd_dialog` |
| 本地实体归档路径（密码 `infect3d`） | [AtomicStealer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/AtomicStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AtomicStealer.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **像素级假系统偏好设置弹窗铁证**：Universal Fat 二进制（Ad-Hoc `huy-5555...`）明文包含完整伪造弹窗参数：调用系统原生图标 `System:Library:CoreServices:...`、标题强设为 `"System Preferences"`、正文谎称 `"macOS needs to access System settings..."` 并附 `password-entered` 状态校验。
- **六维窃密行为全命中**：同步命中 `osascript_hidden_pwd_dialog`、`dscl_pwd_verify`、`keychain_theft`、`browser_or_wallet_theft` 与 `app_data_harvest`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_tradingview_app_lure`, `fake_system_preferences_icon_pwd_dialog`, `live_dscl_password_verification`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_huy`, `osascript_hidden_answer_loop`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
