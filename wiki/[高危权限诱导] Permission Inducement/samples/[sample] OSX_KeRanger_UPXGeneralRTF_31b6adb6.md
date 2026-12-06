---
title: "[sample] OSX_KeRanger_UPXGeneralRTF_31b6adb6（供应链污染Transmission镜像：UPX加壳Mach-O伪装成General.rtf文稿）"
category: 高危权限诱导
platform: macOS
family: OSX.KeRanger
sha256: 31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9
archive_sha256: 6b592f84ab3121abc7f1111d18886c1819f85476b09759e8afba2088987617aa
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] OSX.KeRanger混入带合法开发者签名的Transmission官方磁盘映像绕过Gatekeeper加密勒索案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KeRanger.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KeRanger.zip"
attack_surface: ["macos_supply_chain_trojanized_dmg", "macos_ransomware"]
coercion_mechanisms: ["official_transmission_dmg_supply_chain_trust"]
evasion_techniques: ["rtf_filename_macho_camouflage", "upx_macho_packing", "72h_delayed_encryption_timer"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.KeRanger]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_KeRanger_UPXGeneralRTF_31b6adb6（供应链污染Transmission镜像：UPX加壳Mach-O伪装成General.rtf文稿）

> **一句话核心结论**：真实 Objective-See `KeRanger.zip` 实测恶意载荷 `General.rtf`（`31b6adb633cf`，4.26 MB 归档），藏身被入侵的知名下载工具 Transmission 合法签名 DMG 内，实为经 UPX 加壳（`upx[.]sf[.]net`）的 Mach-O 勒索二进制，潜伏 3 天后加密全盘文件。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9` |
| 归档包 SHA-256 / 体积 | `6b592f84ab3121abc7f1111d18886c1819f85476b09759e8afba2088987617aa` / `4,264,173` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.KeRanger** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.KeRanger混入带合法开发者签名的Transmission官方磁盘映像绕过Gatekeeper加密勒索案]] |
| 归档内核心路径 | `KeRanger/General.rtf` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `packed_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infect3d`） | [KeRanger.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/KeRanger.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KeRanger.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **文稿后缀 + UPX 加壳双重伪装**：名为 `General.rtf` 的资源文件实为 x86_64 Mach-O 且经 UPX 压缩（动态库路径被压缩变形），混入合法签名的官方安装包绕过 Gatekeeper。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_supply_chain_trojanized_dmg`, `macos_ransomware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`official_transmission_dmg_supply_chain_trust`
- **对抗规避手法（`evasion_techniques`）**：`rtf_filename_macho_camouflage`, `upx_macho_packing`, `72h_delayed_encryption_timer`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
