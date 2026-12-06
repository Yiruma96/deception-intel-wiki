---
title: "[sample] OSX_BirdMiner_AntiActivityMonitor_904ad9bc（盗版Ableton安装器藏QEMU挖矿+检测Activity Monitor自动卸载隐身脚本）"
category: 高危权限诱导
platform: macOS
family: OSX.BirdMiner
sha256: 904ad9bc506a09be0bb83079c07e9a93c99ba5d42ac89d444374d80efd7d8c11
archive_sha256: 8b66c31cc54ba92477bd59abb5a9ec2a2ec22afb8851b6a3aabe3d61849b6b76
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] OSX.BirdMiner寄生破解版Ableton音乐制作PKG安装器附带说明文档手把手诱导进入安全设置点Open Anyway案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BirdMiner.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BirdMiner.zip"
attack_surface: ["macos_trojanized_pirated_installer", "macos_anti_inspection_evasion"]
coercion_mechanisms: ["pirated_ableton_open_anyway_manual_guide"]
evasion_techniques: ["pgrep_activity_monitor_self_unload", "embedded_qemu_linux_vm_miner", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.BirdMiner]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_BirdMiner_AntiActivityMonitor_904ad9bc（盗版Ableton安装器藏QEMU挖矿+检测Activity Monitor自动卸载隐身脚本）

> **一句话核心结论**：真实 Objective-See `BirdMiner.zip` 实测套件（`arachnoidal` `904ad9bc506a` + 守护脚本 `tonsillith`），借盗版音乐软件附带图文指导点击 `Open Anyway` 落地，内藏 QEMU 虚拟机挖矿并通过 `pgrep "Activity Monitor"` 在用户打开活动监视器瞬间自动 `launchctl unload` 隐身。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `904ad9bc506a09be0bb83079c07e9a93c99ba5d42ac89d444374d80efd7d8c11` |
| 归档包 SHA-256 / 体积 | `8b66c31cc54ba92477bd59abb5a9ec2a2ec22afb8851b6a3aabe3d61849b6b76` / `3,962,832` 字节（含 `6` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.BirdMiner** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.BirdMiner寄生破解版Ableton音乐制作PKG安装器附带说明文档手把手诱导进入安全设置点Open Anyway案]] |
| 归档内核心路径 | `BirdMiner/arachnoidal` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [BirdMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BirdMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BirdMiner.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **反人工排查动态隐身铁证**：包内 `tonsillith` Bash 脚本明文执行 `pgrep "Activity Monitor"`，一旦返回 0 立即调用 `launchctl unload -w /Library/LaunchDaemons/com.unshavedly.plist` 暂停进程，完美对抗人工性能排查；同时关联 `qemu.org` 虚拟化运行载荷。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pirated_installer`, `macos_anti_inspection_evasion`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`pirated_ableton_open_anyway_manual_guide`
- **对抗规避手法（`evasion_techniques`）**：`pgrep_activity_monitor_self_unload`, `embedded_qemu_linux_vm_miner`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
