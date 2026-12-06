---
title: "[sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e（macOS ARM64超轻WebSocket阶段加载器ws_stager_darwin_arm64：34.6KB精简Ad-Hoc内存加载远控跳板）"
category: APT攻击
platform: macOS/Mach-O
family: WS-Stager-Darwin
sha256: 8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d
archive_sha256: 828c9cbde332e50f191380d369a768233e6db617b6cd75eca705b40bd39b0dbb
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8fed438ede573781\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_websocket_c2_stager
  - macos_apple_silicon_memory_loader
coercion_mechanisms:
  - social_engineered_mac_command_or_installer_stager
evasion_techniques:
  - minimal_34_6kb_arm64_websocket_stager
  - adhoc_codesign_ws_stager_darwin_arm64
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e（macOS ARM64超轻WebSocket阶段加载器ws_stager_darwin_arm64：34.6KB精简Ad-Hoc内存加载远控跳板）

> **一句话画像**：本地 MalwareBazaar macOS 样本库捕获的 **34.6 KB 超轻量级 Apple Silicon WebSocket 阶段加载器**（`arm64` Ad-Hoc，代码签名 ID 直接保留工程构建名 **`ws_stager_darwin_arm64`**）：仅 34.6 KB 却专职通过 WebSocket 隧道从远端拉取并在内存展开大型二阶段远控后门（如 `VShell`/C2 植入体），极大降低一阶段落地体积与静态检测暴露面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/Mach-O` / `WS-Stager-Darwin` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho` / `arm64` / `34,627` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `ws_stager_darwin_arm64` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8fed438ede573781/8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8fed438ede573781\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip`) |
| 挂载主事件档案 | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 实际攻击手法与静态逆向实证

- **红队/APT 模块化分阶段投递铁证**：内部 `LC_CODE_SIGNATURE` 明确写明 `ws_stager_darwin_arm64`，与同库 5.77 MB 全功能 `VShell` 形成“34 KB WebSocket 一阶段轻跳板 -> 内存加载大型后门”的现代 macOS APT 标准两段式投递架构。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_websocket_c2_stager, macos_apple_silicon_memory_loader`
  - 诱导/胁迫机制：`social_engineered_mac_command_or_installer_stager`
  - 规避与对抗特征：`minimal_34_6kb_arm64_websocket_stager, adhoc_codesign_ws_stager_darwin_arm64`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中含 `stager`/`beacon`/`implant` 特征构建名的无公证 Ad-Hoc 30 KB 级 ARM64 Mach-O。
  - **HSDR（高敏行为识别）**：实时阻断无公证轻量进程经 WebSocket 建立异常加密隧道并在内存映射执行二阶段 Mach-O 载荷。
