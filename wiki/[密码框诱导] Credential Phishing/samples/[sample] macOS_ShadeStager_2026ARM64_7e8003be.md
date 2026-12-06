---
title: "[sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）"
category: 密码框诱导
platform: macOS
family: ShadeStager-2026
sha256: 7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156
archive_sha256: 473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e8003bee92832b6\ShadeStager"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShadeStager.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_2026_arm64_rust_stager
  - macos_osascript_and_wallet_stealer
coercion_mechanisms:
  - trojanized_macos_app_stager_lure
evasion_techniques:
  - native_arm64_adhoc_rust_binary_1_65mb
  - http3_reqwest_stealth_c2
  - launchd_persistence
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）

> **一句话画像**：**2026 年 4 月** Mosyle 曝光的免杀 macOS 威胁 `ShadeStager` 原生 **ARM64** Rust 实样（1.65 MB，`codesign_id=shade_stager-5d3341811fc0fa6c`）：临时签名无有效开发者证书，组合 `osascript`、`launchd` 持久化与 `wallet_browser` 窃密模块绕过传统签名型 AV。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156` |
| 归档包 SHA-256 | `473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `ShadeStager-2026` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ShadeStager/ShadeStager` / `1,653,584` 字节 |
| 载荷形态 / 签名链 | `Mach-O arm64` / `Ad-Hoc 临时签名` (`id=shade_stager-5d3341811fc0fa6c`) |
| 静态高敏行为命中 | `launchd, osascript, wallet_browser` |
| 本地解包实体路径 | [ShadeStager](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e8003bee92832b6/ShadeStager) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e8003bee92832b6\ShadeStager`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ShadeStager.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ShadeStager.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShadeStager.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 最新 ARM64 Rust 窃密加载器实证**：二进制体积仅 1.65 MB、纯 Apple Silicon 架构且内置 HTTP/2/HTTP/3 栈，印证 2026 年 macOS 窃密器全面转向 Rust ARM64 原生编译。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_2026_arm64_rust_stager, macos_osascript_and_wallet_stealer`
  - 诱导/胁迫机制：`trojanized_macos_app_stager_lure`
  - 规避与对抗特征：`native_arm64_adhoc_rust_binary_1_65mb, http3_reqwest_stealth_c2, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
