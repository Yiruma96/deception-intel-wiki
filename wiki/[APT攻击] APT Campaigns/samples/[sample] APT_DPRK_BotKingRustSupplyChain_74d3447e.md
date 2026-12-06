---
title: "[sample] APT_DPRK_BotKingRustSupplyChain_74d3447e（朝鲜Rust crates.io arrayref供应链投毒ARM64原生后门t_rust_arm64）"
category: APT攻击
platform: macOS
family: BotKing
sha256: 74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306
archive_sha256: 4abd1fc21cdc6b162b4f4c8476201c4cfad22c11e3c29dad354703a64f710471
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BotKing.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BotKing.zip"
attack_surface: ["macos_developer_supply_chain", "macos_apt_implant"]
coercion_mechanisms: ["malicious_rust_crate_dependency_build"]
evasion_techniques: ["rust_arm64_native_implant", "adhoc_t_rust_arm64_id", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, BotKing]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_DPRK_BotKingRustSupplyChain_74d3447e（朝鲜Rust crates.io arrayref供应链投毒ARM64原生后门t_rust_arm64）

> **一句话核心结论**：真实 Objective-See `BotKing.zip` 实测 ARM64 Rust 原生后门 `t_rust_arm64`（`74d3447e7cf9`，1.7 MB），与 Wiz 披露的朝鲜 `arrayref` Rust 生态供应链投毒高度重合，专攻使用 Apple Silicon Mac 的 Web3/区块链开发者终端。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306` |
| 归档包 SHA-256 / 体积 | `4abd1fc21cdc6b162b4f4c8476201c4cfad22c11e3c29dad354703a64f710471` / `1,709,037` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **BotKing** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `BotKing/t_rust_arm64` |
| Mach-O 架构 / 签名链 | `arm64` / `Ad-Hoc 临时签名` (`id=t_rust_arm64`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [BotKing.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BotKing.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BotKing.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **开源包供应链无界面落地边界**：Ad-Hoc ARM64 Rust 载荷在开发者 `cargo build` 阶段静默落地，命中 `browser_or_wallet_theft` 与 `launchd_persist`，此类供应链场景无前端诱骗弹窗，必须依赖 `SG + HSDR`（构建子进程落地未签名二进制并读取钱包/写入持久化）兜底。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_developer_supply_chain`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`malicious_rust_crate_dependency_build`
- **对抗规避手法（`evasion_techniques`）**：`rust_arm64_native_implant`, `adhoc_t_rust_arm64_id`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
