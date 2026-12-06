---
title: "[sample] AMOS_RandomizedAppleScript_397ee604（37KB 20位随机数字标识符混淆AppleScript假密码框与sudo提权窃密）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273
archive_sha256: ea811f53c1064e6e00df41e449b60bcddddf4b8de1e11c9615c0105fe12a54c4
first_seen: 2025-2026
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273.zip"
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_sudo_privesc"]
coercion_mechanisms: ["osascript_hidden_password_dialog_lure"]
evasion_techniques: ["20_digit_random_function_var_obfuscation", "inline_run_script_concatenation", "sudo_stdin_privesc"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] AMOS_RandomizedAppleScript_397ee604（37KB 20位随机数字标识符混淆AppleScript假密码框与sudo提权窃密）

> **一句话核心结论**：37.1 KB 自动化混淆的 AMOS AppleScript 窃密脚本，将全部函数与变量替换为 20 位随机数字标识符（如 `f6683471307722975187`）并以字符串拼接喂给 `osascript -e 'run script ...'`，涵盖假密码框、钥匙串、浏览器/钱包、持久化与 `sudo -S` 八维窃密链。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273` |
| 威胁家族 / 平台 | **AMOS** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内文件名 / 体积 | `397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273.scpt` / `37,122` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, launchd_persist, osascript, osascript_hidden_pwd_dialog, remote_stage_fetch, sudo_stdin_privesc` |
| 本地样本实体路径 | [397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **自动化标识符混淆对抗静态特征**：脚本经专用混淆器生成 `f6683471307722975187(p7538807408459727334)` 等 20 位长随机名函数并逐行以 `& return &` 拼装送入 `run script` 动态解释执行，却仍保留 `osascript_hidden_pwd_dialog`、`keychain_theft`、`browser_or_wallet_theft`、`sudo_stdin_privesc` 与 `launchd_persist` 等 8 类核心行为。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 20 位随机数字命名混淆结构 + `run script` + `hidden answer` 密码框 + `sudo -S` | **直接命中** |
| `HSDR` / `3B-Agent` | 运行期截断 `osascript` 假系统密码框及后续钥匙串访问与 `sudo -S` 提权 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_keychain_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`osascript_hidden_password_dialog_lure`
- **对抗规避手法（`evasion_techniques`）**：`20_digit_random_function_var_obfuscation`, `inline_run_script_concatenation`, `sudo_stdin_privesc`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
