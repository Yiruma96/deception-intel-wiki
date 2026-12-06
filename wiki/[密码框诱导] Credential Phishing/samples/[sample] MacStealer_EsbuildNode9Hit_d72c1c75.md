---
title: "[sample] MacStealer_EsbuildNode9Hit_d72c1c75（1.30MB esbuild Node.js全能macOS窃密器：假密码框+钥匙串+sudo提权+9项行为全命中）"
category: 密码框诱导
platform: macOS
family: MacStealer-EsbuildJS
sha256: d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a
archive_sha256: 4cde4c847f0187a67f8227b44434c71c004bcd90dc1246c198f8be01d7e0d831
first_seen: 2025-2026
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip"
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_browser_credential_theft", "macos_sudo_privesc"]
coercion_mechanisms: ["osascript_hidden_password_dialog_lure", "developer_npm_or_node_bundle_delivery"]
evasion_techniques: ["esbuild_commonjs_1_3mb_bundle", "quarantine_bypass", "github_api_stage_resolution", "sudo_stdin_privesc"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-EsbuildJS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_EsbuildNode9Hit_d72c1c75（1.30MB esbuild Node.js全能macOS窃密器：假密码框+钥匙串+sudo提权+9项行为全命中）

> **一句话核心结论**：1.30 MB esbuild 打包的 Node.js macOS 全栈窃密载荷，静态一次性命中 9 项高敏行为（`osascript` 隐藏密码弹窗、钥匙串转储、浏览器/钱包窃取、`sudo -S` 提权、清除隔离标志与 LaunchAgents 持久化），指向公网 IP `208[.]76[.]223[.]59/p2p` 与 `217[.]69[.]11[.]99/env/...`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a` |
| 威胁家族 / 平台 | **MacStealer-EsbuildJS** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内文件名 / 体积 | `d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.js` / `1,300,044` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, launchd_persist, osascript, osascript_hidden_pwd_dialog, quarantine_bypass, remote_stage_fetch, sudo_stdin_privesc` |
| 本地样本实体路径 | [d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d72c1c75958ad7c68ef2fb2480fa9ebe185e457f3b62047b31565857fa06a51a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Node.js 生态跨平台窃密演进**：脚本采用 `esbuild`（`__commonJS` / `__getOwnPropNames`）将依赖与窃密逻辑打成单文件 1.3 MB JS 包，专攻开发者终端环境。
- **九维高敏能力全覆盖**：静态检出 `osascript_hidden_pwd_dialog`、`keychain_theft`、`browser_or_wallet_theft`、`app_data_harvest`、`sudo_stdin_privesc`、`quarantine_bypass`、`launchd_persist` 与 `remote_stage_fetch`，混合使用直连 IP 接口与 `api[.]github[.]com/repos/` 拉取辅助组件。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 单体 esbuild JS 脚本同时含 `osascript` 隐藏密码框 + Keychain + `sudo -S` + 裸 IP 外传 | **直接命中** |
| `HSDR` | 监测 `node` 进程派生 `osascript` 索要系统密码并访问钥匙串与浏览器凭据库 | **直接命中** |
| `3B-Agent` | 核验弹窗属主为 `node/osascript` 而非系统设置进程，即时阻断密码输入 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`osascript_hidden_password_dialog_lure`, `developer_npm_or_node_bundle_delivery`
- **对抗规避手法（`evasion_techniques`）**：`esbuild_commonjs_1_3mb_bundle`, `quarantine_bypass`, `github_api_stage_resolution`, `sudo_stdin_privesc`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
