---
title: "[sample] DevilRobber_1PasswordDump_79432096（盗版软件捆绑窃密实证：定向检索1Password.agilekeychain并导出系统钥匙串s_dump.txt）"
category: 密码框诱导
platform: macOS
family: DevilRobber
sha256: 79432096c5b53c4439147911345afc7b3a9eae31b2fff38e5d0b91ed96111399
archive_sha256: 2dcb34550477746f7e10228c78d8c8b267a77cbbd39ca71cc702acc64f348ebb
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DevilRobber.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DevilRobber.zip"
attack_surface: ["macos_password_manager_theft", "macos_keychain_theft", "macos_trojanized_pirated_installer"]
coercion_mechanisms: ["pirated_graphic_app_bundle_lure"]
evasion_techniques: ["hidden_evocam4_fxagent_launch", "1password_agilekeychain_targeting", "gpu_miner_bundled_cover"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, DevilRobber]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] DevilRobber_1PasswordDump_79432096（盗版软件捆绑窃密实证：定向检索1Password.agilekeychain并导出系统钥匙串s_dump.txt）

> **一句话核心结论**：真实 Objective-See `DevilRobber.zip` 实测样本集（含 `launch.sh` 隐匿路径 `Library/evoCam4/fxagent` 与 `DiabloMiner`），静态直出定向检测 `1Password/1Password.agilekeychain` 及 `keychain -d > s_dump.txt` 导出系统密码库命令，揭示密码管理器保险库同样是端侧重点防护对象。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `79432096c5b53c4439147911345afc7b3a9eae31b2fff38e5d0b91ed96111399` |
| 归档包 SHA-256 / 体积 | `2dcb34550477746f7e10228c78d8c8b267a77cbbd39ca71cc702acc64f348ebb` / `9,993,441` 字节（含 `46` 项） |
| 威胁家族 / 平台 / 来源池 | **DevilRobber** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |
| 归档内核心路径 | `DevilRobber/Twitterrific/bin/DiabloMiner/target/libs/natives/macosx/liblwjgl.jnilib` |
| Mach-O 架构 / 签名链 | `Mach-O` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, keychain_theft, launchd_persist, osascript` |
| 本地实体归档路径（密码 `infect3d`） | [DevilRobber.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/DevilRobber.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DevilRobber.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **密码管理器 + 钥匙串双目标实证**：静态串直接暴露对 `1Password.agilekeychain` 的探测与 `keychain -d > s_dump.txt` 转储命令，同时命中 `browser_or_wallet_theft`、`osascript` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_password_manager_theft`, `macos_keychain_theft`, `macos_trojanized_pirated_installer`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`pirated_graphic_app_bundle_lure`
- **对抗规避手法（`evasion_techniques`）**：`hidden_evocam4_fxagent_launch`, `1password_agilekeychain_targeting`, `gpu_miner_bundled_cover`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
