---
title: "[sample] Activator_PiratedTorrentGUI_37348e18（BT盗版激活器Universal Fat假GUI诱骗提权与加密钱包窃密）"
category: 密码框诱导
platform: macOS
family: Activator
sha256: 37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f
archive_sha256: 46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Activator.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Activator.zip"
attack_surface: ["macos_trojanized_pirated_installer", "macos_crypto_wallet_theft", "macos_admin_elevation"]
coercion_mechanisms: ["pirated_macos_app_crack_activator_gui"]
evasion_techniques: ["universal_fat_adhoc_dash_gui", "auth_exec_privs_elevation", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Activator]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Activator_PiratedTorrentGUI_37348e18（BT盗版激活器Universal Fat假GUI诱骗提权与加密钱包窃密）

> **一句话核心结论**：真实 Objective-See `Activator.zip` 实测载荷 `GUI`（`37348e1864b8`，Universal Fat，Ad-Hoc 极简标识 `-.GUI`），伪装成 BT 种子盗版 Mac 软件激活器界面，借 `AuthorizationExecuteWithPrivileges` 诱骗管理员密码后窃取加密钱包并植入持久化后门。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f` |
| 归档包 SHA-256 / 体积 | `46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207` / `109,951` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **Activator** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |
| 归档内核心路径 | `Activator/GUI` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=-.GUI`) |
| 静态命中行为特征 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [Activator.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Activator.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Activator.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **盗版激活器社工面**：链接 `AppKit` 与 `Security.framework`，静态命中 `auth_exec_privs`、`browser_or_wallet_theft` 与 `launchd_persist`，以“一键免费激活昂贵商业软件”诱导开发者与设计师主动越过 Gatekeeper 并输密提权。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pirated_installer`, `macos_crypto_wallet_theft`, `macos_admin_elevation`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`pirated_macos_app_crack_activator_gui`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_dash_gui`, `auth_exec_privs_elevation`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
