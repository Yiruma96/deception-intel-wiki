---
title: "[sample] APT_Lazarus_WatchCat_3bb96bfa（朝鲜Lazarus 19KB超轻量macOS加密交易后门WatchCat）"
category: APT攻击
platform: macOS
family: OSX.WatchCat
sha256: 3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93
archive_sha256: 2919072fee2918e0a5267a933b1175b7afa303e1ca92f0d27a1c55b33b1db067
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WatchCat.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WatchCat.zip"
attack_surface: ["macos_apt_implant", "macos_trojanized_crypto_app"]
coercion_mechanisms: ["fake_crypto_trading_app_lure"]
evasion_techniques: ["ultra_compact_19kb_macho", "adhoc_watchcat_codesign", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.WatchCat]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_Lazarus_WatchCat_3bb96bfa（朝鲜Lazarus 19KB超轻量macOS加密交易后门WatchCat）

> **一句话核心结论**：真实 Objective-See `WatchCat.zip` 实测样本（`3bb96bfaf492`，仅 19 KB），朝鲜 Lazarus 针对加密货币从业者的超轻量原生 macOS 后门（Ad-Hoc `watchcat-5555...`），链接 `libcurl.4.dylib` 并借 LaunchAgents 静默驻留拉取指令。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93` |
| 归档包 SHA-256 / 体积 | `2919072fee2918e0a5267a933b1175b7afa303e1ca92f0d27a1c55b33b1db067` / `19,273` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.WatchCat** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `WatchCat/WatchCat` |
| Mach-O 架构 / 签名链 | `x86_64` / `Ad-Hoc 临时签名` (`id=watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [WatchCat.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WatchCat.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WatchCat.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **19 KB 极简驻留体**：短小精悍的 x86_64 Mach-O（Ad-Hoc 临时签名），静态检出 `launchd_persist` 与 `libcurl` 外联框架，配合假加密货币看盘应用实施长期定向控制。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_trojanized_crypto_app`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_crypto_trading_app_lure`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_19kb_macho`, `adhoc_watchcat_codesign`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
