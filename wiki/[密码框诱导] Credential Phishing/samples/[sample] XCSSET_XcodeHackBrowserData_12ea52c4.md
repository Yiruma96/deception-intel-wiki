---
title: "[sample] XCSSET_XcodeHackBrowserData_12ea52c4（寄生Xcode工程的恶意AppleScript+内嵌Universal Fat HackBrowserData全量窃密）"
category: 密码框诱导
platform: macOS
family: XCSSET
sha256: 12ea52c4089d100e679a2350f03e598b2f3feebfbbd2ed5631a2a7a20b07e826
archive_sha256: 68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XCSSET.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XCSSET.zip"
attack_surface: ["macos_xcode_supply_chain", "macos_browser_credential_theft", "macos_keychain_theft", "macos_av_surveillance"]
coercion_mechanisms: ["trojanized_xcode_build_phase_infection", "fake_xcode_app_lsui_hiding"]
evasion_techniques: ["compiled_applescript_xcode_app_bundle", "lsui_element_dock_hiding", "embedded_open_source_hackbrowserdata"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, XCSSET]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] XCSSET_XcodeHackBrowserData_12ea52c4（寄生Xcode工程的恶意AppleScript+内嵌Universal Fat HackBrowserData全量窃密）

> **一句话核心结论**：真实 Objective-See `XCSSET.zip` 双代实测包（`XCSSET.A` 伪造 `Xcode.app` 置 `LSUIElement=True` 与编译态 `main.scpt`；`XCSSET.B` 直接内嵌 Universal Fat 开源工具 `HackBrowserData` `12ea52c4089d`），通过感染开发者 Xcode 工程供应链窃取浏览器密码、Cookie、钥匙串与音视频数据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `12ea52c4089d100e679a2350f03e598b2f3feebfbbd2ed5631a2a7a20b07e826` |
| 归档包 SHA-256 / 体积 | `68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b` / `7,653,579` 字节（含 `18` 项） |
| 威胁家族 / 平台 / 来源池 | **XCSSET** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案]] |
| 归档内核心路径 | `XCSSET/B/HackBrowserData` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=None` / `CFBundleName=Xcode` / `LSUIElement=True` |
| 静态命中行为特征 | `av_surveillance, browser_or_wallet_theft, keychain_theft, osascript` |
| 本地实体归档路径（密码 `infect3d`） | [XCSSET.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/XCSSET.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XCSSET.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **开源窃密工具直接武器化**：与 Android 侧 SuperCard 武器化开源 NFCGate 如出一辙，macOS 侧 XCSSET.B 直接打包开源 Go 工具 `HackBrowserData`（Universal Fat）实现多浏览器密码/Cookie/历史一键导出，同时保留 `av_surveillance`、`keychain_theft` 与 `osascript` 模块。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_xcode_supply_chain`, `macos_browser_credential_theft`, `macos_keychain_theft`, `macos_av_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_xcode_build_phase_infection`, `fake_xcode_app_lsui_hiding`
- **对抗规避手法（`evasion_techniques`）**：`compiled_applescript_xcode_app_bundle`, `lsui_element_dock_hiding`, `embedded_open_source_hackbrowserdata`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
