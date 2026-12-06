---
title: "[sample] KoiStealer_VisualStudioHelper_adde2970（2.8MB Universal Fat冒充VisualStudioHelper+7项行为含check_valid_pass验密）"
category: 密码框诱导
platform: macOS
family: KoiStealer
sha256: adde2970b40634e91b9ef8520f8e50eaa7901a65f9230e65d7995ac1a47700ef
archive_sha256: 83bb2328002335affedb0df26725856bfe02e755550750be73a3f7ba62409eec
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KoiStealer.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KoiStealer.zip"
attack_surface: ["macos_fake_password_dialog", "macos_browser_credential_theft", "macos_crypto_wallet_theft"]
coercion_mechanisms: ["developer_ide_helper_masquerade", "osascript_hidden_password_dialog_lure"]
evasion_techniques: ["universal_fat_rust_binary", "adhoc_update_agent_id", "launchd_and_cron_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, KoiStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] KoiStealer_VisualStudioHelper_adde2970（2.8MB Universal Fat冒充VisualStudioHelper+7项行为含check_valid_pass验密）

> **一句话核心结论**：真实 Objective-See `KoiStealer.zip` 实测样本（`VisualStudioHelper`，`adde2970b406`，2.8 MB Universal Fat），冒充微软开发辅助工具（Ad-Hoc `update_agent-902af887...`），命中 7 项高危行为并暴露 `check_valid_pass`、`check_cron_asked` 与 `grab_folder_name` 窃密模块。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `adde2970b40634e91b9ef8520f8e50eaa7901a65f9230e65d7995ac1a47700ef` |
| 归档包 SHA-256 / 体积 | `83bb2328002335affedb0df26725856bfe02e755550750be73a3f7ba62409eec` / `2,803,307` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **KoiStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |
| 归档内核心路径 | `KoiStealer/VisualStudioHelper` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=update_agent-902af8874c22a5b7`) |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft, dns_or_proxy_hijack, launchd_persist, osascript, osascript_hidden_pwd_dialog, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [KoiStealer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/KoiStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KoiStealer.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **面向开发者的 Rust 双架构窃密器**：保留 Rust 特征符号与 `display dialog`、`check_valid_pass`、`grab_folder_name`、`check_cron_asked` 等核心逻辑串，同时命中 `osascript_hidden_pwd_dialog`、`browser_or_wallet_theft`、`app_data_harvest`、`dns_or_proxy_hijack` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_browser_credential_theft`, `macos_crypto_wallet_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`developer_ide_helper_masquerade`, `osascript_hidden_password_dialog_lure`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_rust_binary`, `adhoc_update_agent_id`, `launchd_and_cron_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
