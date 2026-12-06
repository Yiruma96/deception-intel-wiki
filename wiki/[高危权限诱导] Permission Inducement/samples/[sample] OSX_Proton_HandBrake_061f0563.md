---
title: "[sample] OSX_Proton_HandBrake_061f0563（供应链投毒伪造fr.handbrake.activity_agent骗取root密码+Firefox凭据窃密脚本）"
category: 高危权限诱导
platform: macOS
family: OSX.Proton
sha256: 061f056338e00d38cdfb6b1f40d8e4f8d3f1d7214f6d9a48d0d91d766b7574b7
archive_sha256: 73983011a961fcbdff5682986a3f871b6c1638fdc088edd21e368ba16912c7f5
first_seen: Historical/LocalPool
parent_event: "[[[事件] OSX.Proton克隆赛门铁克官方安全博客谎报木马疫情诱导下载签名假专杀工具骗取明文root密码案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Proton.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Proton.zip"
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_browser_credential_theft", "macos_sudo_privesc"]
coercion_mechanisms: ["trojanized_handbrake_updater_lure", "fake_admin_password_elevation_prompt"]
evasion_techniques: ["lsui_element_dock_hiding", "hijacked_handbrake_bundle_id", "sudo_stdin_pipe_privesc", "firefox_profile_bash_harvester"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Proton]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_Proton_HandBrake_061f0563（供应链投毒伪造fr.handbrake.activity_agent骗取root密码+Firefox凭据窃密脚本）

> **一句话核心结论**：真实 Objective-See `Proton.zip` 实测样本集（含 `Proton.B` `activity_agent.app` 与 `Proton.C` `Updater.app`），劫持开源转码器标识 `fr.handbrake.activity_agent` 并置 `LSUIElement=True`，诱骗管理员密码后以 `sudo -S` 提权转储钥匙串，并内附 `mozilla.sh` 脚本批量提取 Firefox 凭据配置。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `061f056338e00d38cdfb6b1f40d8e4f8d3f1d7214f6d9a48d0d91d766b7574b7` |
| 归档包 SHA-256 / 体积 | `73983011a961fcbdff5682986a3f871b6c1638fdc088edd21e368ba16912c7f5` / `62,566,185` 字节（含 `28` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Proton** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.Proton克隆赛门铁克官方安全博客谎报木马疫情诱导下载签名假专杀工具骗取明文root密码案]] |
| 归档内核心路径 | `Proton/Proton.C/Updater.app/Contents/MacOS/Updater` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=fr.handbrake.activity_agent` / `LSUIElement=True` |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, launchd_persist, remote_stage_fetch, sudo_stdin_privesc` |
| 本地实体归档路径（密码 `infect3d / infected`） | [Proton.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Proton.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Proton.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **供应链组件仿冒与隐身**：`Proton.B/activity_agent.app/Contents/Info.plist` 将 `CFBundleIdentifier` 伪装为 `fr.handbrake.activity_agent` 且配置 `LSUIElement=True` 后台隐藏；`Proton.C` 伪装为 `Updater.app`。
- **六维窃密与提权能力全命中**：静态剖析同时命中 `keychain_theft`、`browser_or_wallet_theft`、`app_data_harvest`、`sudo_stdin_privesc`、`launchd_persist` 与 `remote_stage_fetch`，二进制中含 `PasswordAuthentication:` 及加盐加密外传接口。
- **独立浏览器收割脚本实证**：包内直接检出 `Resources/mozilla.sh`，定位 `~/Library/Application Support/Firefox/profiles.ini` 解析全部用户配置目录窃取浏览器登录库与 Cookie。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非官方签名的 `fr.handbrake.*` 隐藏应用包内嵌 `mozilla.sh` Firefox 窃取脚本 + `sudo -S` + 钥匙串读取 | **直接命中** |
| `HSDR` | 拦截转码/更新进程调用 `sudo -S`、批量读取 Firefox Profile 与钥匙串数据库 | **直接命中** |
| `3B-Agent` | 识别假更新器/专杀工具索要管理员明文密码的异常权限请求 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_handbrake_updater_lure`, `fake_admin_password_elevation_prompt`
- **对抗规避手法（`evasion_techniques`）**：`lsui_element_dock_hiding`, `hijacked_handbrake_bundle_id`, `sudo_stdin_pipe_privesc`, `firefox_profile_bash_harvester`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
