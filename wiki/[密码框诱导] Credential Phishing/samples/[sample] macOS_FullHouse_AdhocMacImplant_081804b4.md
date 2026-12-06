---
title: "[sample] macOS_FullHouse_AdhocMacImplant_081804b4（OSX.FullHouse 2.84MB临时签名macOS跨平台窃密与远控植入体）"
category: 密码框诱导
platform: macOS
family: OSX.FullHouse
sha256: 081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48
archive_sha256: 78fac43e01eb4c2a354a3a7ca82268a4ef6a8da59d3b37e1a2dbfc3fff98f200
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\081804b491c70bfa\GoogleSoftwareUpdate"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FullHouse.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_adhoc_encrypted_comms_implant
coercion_mechanisms:
  - trojanized_mac_app_delivery_lure
evasion_techniques:
  - 2_84mb_adhoc_x86_64_binary_mac_uuid
  - passwordbasedmac_encrypted_c2_channel
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_FullHouse_AdhocMacImplant_081804b4（OSX.FullHouse 2.84MB临时签名macOS跨平台窃密与远控植入体）

> **一句话画像**：2.84 MB 临时签名 x86_64 植入体 `OSX.FullHouse`（`codesign_id=mac-55554944a71effc0...`）：内置 `PasswordRecipientInfo`/`PasswordBasedMAC` 加密通信栈规避明文流量检测，面向企业 macOS 终端实施持久化凭据与文件窃取。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.FullHouse` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `FullHouse/GoogleSoftwareUpdate` / `Mach-O x86_64` / `2,844,608` 字节 |
| 签名链 / 行为命中 | `Ad-Hoc 临时签名` (`id=mac-55554944a71effc0545733dba8202520915c683d`) / `archive_or_packed` |
| 本地解包实体路径 | [GoogleSoftwareUpdate](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/081804b491c70bfa/GoogleSoftwareUpdate) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\081804b491c70bfa\GoogleSoftwareUpdate`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [FullHouse.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FullHouse.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FullHouse.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **内建加密通信原语的临时签名植入体**：静态特征无明文 C2 URL，须依托 `SG` 签名异常与 `HSDR` 行为监控捕获。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_adhoc_encrypted_comms_implant`
  - 诱导/胁迫机制：`trojanized_mac_app_delivery_lure`
  - 规避与对抗特征：`2_84mb_adhoc_x86_64_binary_mac_uuid, passwordbasedmac_encrypted_c2_channel`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
