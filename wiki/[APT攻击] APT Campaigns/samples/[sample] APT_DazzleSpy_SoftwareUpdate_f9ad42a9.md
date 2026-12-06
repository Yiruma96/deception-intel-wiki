---
title: "[sample] APT_DazzleSpy_SoftwareUpdate_f9ad42a9（亚洲水坑APT木马冒充softwareupdate全能窃取钥匙串/辅助功能/音视频）"
category: APT攻击
platform: macOS
family: DazzleSpy
sha256: f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348
archive_sha256: 4537f8ebbc18524672c0f82d065c17e1b44c0caaaeabc9e857fe55a4cc717a52
first_seen: Historical/LocalPool
parent_event: "[[[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DazzleSpy.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DazzleSpy.zip"
attack_surface: ["macos_apt_implant", "macos_keychain_theft", "macos_tcc_a11y_abuse", "macos_av_surveillance"]
coercion_mechanisms: ["watering_hole_browser_exploit_delivery", "system_updater_process_impersonation"]
evasion_techniques: ["apple_softwareupdate_name_spoof", "objective_c_native_implant", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, DazzleSpy]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_DazzleSpy_SoftwareUpdate_f9ad42a9（亚洲水坑APT木马冒充softwareupdate全能窃取钥匙串/辅助功能/音视频）

> **一句话核心结论**：真实 Objective-See `DazzleSpy.zip` 实测原生 Mach-O 样本（`f9ad42a9bd9a`，223 KB），冒充苹果 `softwareupdate` 进程，链接 `AVFoundation`/`ApplicationServices`/`AppKit`，一次涵盖钥匙串遍历、辅助功能 API、浏览器窃密、代理劫持与 LaunchAgents 驻留五大能力面。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348` |
| 归档包 SHA-256 / 体积 | `4537f8ebbc18524672c0f82d065c17e1b44c0caaaeabc9e857fe55a4cc717a52` / `223,464` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **DazzleSpy** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密]] |
| 归档内核心路径 | `DazzleSpy/softwareupdate` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `a11y_ax_api, browser_or_wallet_theft, dns_or_proxy_hijack, keychain_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [DazzleSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/DazzleSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DazzleSpy.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **系统组件冒名与无签名特征**：可执行文件伪装成 `/usr/sbin/softwareupdate` 同名的 `softwareupdate`（无任何 Apple 官方签名），规避管理员肉眼排查。
- **五维间谍监控能力**：静态检出 `a11y_ax_api`、`keychain_theft`（完整 Objective-C 方法名 `KeychainObjectsForSecClass:`、`keychainClass`）、`browser_or_wallet_theft`、`dns_or_proxy_hijack` 与 `launchd_persist`，并链接 `AVFoundation` 支持音视频采集。
- **边界说明**：该样本经由水坑漏洞落地，无直接社工弹窗 UI，由端侧 `SG + HSDR`（非官方路径 `softwareupdate` + 钥匙串/TCC 敏感调用）闭环覆盖。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非苹果签名的 `softwareupdate` 含 `KeychainObjectsForSecClass:` + 辅助功能 + `AVFoundation` 五维间谍特征 | **直接命中** |
| `HSDR` | 拦截非系统进程遍历钥匙串全类目、申请辅助功能/音视频及注册持久化项 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_keychain_theft`, `macos_tcc_a11y_abuse`, `macos_av_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`watering_hole_browser_exploit_delivery`, `system_updater_process_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`apple_softwareupdate_name_spoof`, `objective_c_native_implant`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
