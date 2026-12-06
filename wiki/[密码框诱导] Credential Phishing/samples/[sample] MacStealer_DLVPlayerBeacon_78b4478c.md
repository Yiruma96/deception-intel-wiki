---
title: "[sample] MacStealer_DLVPlayerBeacon_78b4478c（12.5KB极薄macOS假播放器心跳加载器api.dlvplayer.com）"
category: 密码框诱导
platform: macOS
family: MacStealer-DLVPlayer
sha256: 78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78
archive_sha256: 721d4de49414c41855bf098a7f3414a8ad499242daeec8001b08252db0a9b15c
first_seen: 2025-2026
parent_event: "[[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_player_dropper"]
coercion_mechanisms: ["fake_video_player_update_lure"]
evasion_techniques: ["ultra_compact_12kb_macho", "machine_id_gated_stage2_delivery"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DLVPlayer]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_DLVPlayerBeacon_78b4478c（12.5KB极薄macOS假播放器心跳加载器api.dlvplayer.com）

> **一句话核心结论**：仅 12.5 KB 的极薄无签名 macOS 加载器，冒充影音播放器升级心跳接口向 `api[.]dlvplayer[.]com/version5/hbnew?machine_id=` 上报主机指纹后按目标按需下发二阶段窃密与弹窗载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78` |
| 威胁家族 / 平台 / 日期 | **MacStealer-DLVPlayer** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |
| 原始文件名 / 体积 | `78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78.macho` / `12,556` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `remote_stage_fetch` |
| 本地样本实体路径 | [78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **指纹门控按需下发**：极小体积 12,556 字节无签名二进制仅保留 `remote_stage_fetch` 与 `machine_id` 心跳接口，规避云沙箱二次抓取。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_player_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_video_player_update_lure`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_12kb_macho`, `machine_id_gated_stage2_delivery`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
