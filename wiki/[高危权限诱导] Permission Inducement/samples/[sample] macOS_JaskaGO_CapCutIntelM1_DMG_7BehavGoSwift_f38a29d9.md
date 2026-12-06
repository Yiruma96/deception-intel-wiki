---
title: "[sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9（JaskaGO假CapCut双架构DMG安装器：Go+Swift混合窃密+全中osascript/Keychain/钱包/Launchd/去隔离/提权7大行为）"
category: 高危权限诱导
platform: macOS/DMG
family: JaskaGO
sha256: f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f
archive_sha256: ba72cdf849fbcf7cbf2c1e37c946922e8c285c62732ff4caddda7470a88e52f1
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f38a29d96eee9655\Capcut_Installer_Intel_M1.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JaskaGO.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_software_dmg_installer
  - macos_osascript_pwd_and_sudo_privesc
coercion_mechanisms:
  - fake_capcut_intel_m1_installer_gatekeeper_bypass_lure
evasion_techniques:
  - golang_plus_swift_hybrid_12mb_dmg
  - quarantine_xattr_strip_and_launchagents_runatload
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9（JaskaGO假CapCut双架构DMG安装器：Go+Swift混合窃密+全中osascript/Keychain/钱包/Launchd/去隔离/提权7大行为）

> **一句话画像**：典型跨平台 Go+Swift 窃密实样 **`JaskaGO`**（12.0 MB 磁盘映像 `Capcut_Installer_Intel_M1.dmg`）：精准蹭热门剪辑软件 **CapCut（剪映国际版）** 热度并冠以 `Intel_M1` 双架构名义诱导搜索下载，静态单文件**一次性命中全部 7 项高危 macOS 窃密行为**（`osascript` 假弹窗、`keychain`、`wallet`、`launchd` `RunAtLoad`、`quarantine_strip`、`browser_notes` 与 `admin_privesc`），镜像内清晰暴露 Go JSON 外传结构 `Keychain json:"keychain" BasePath Profiles`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `JaskaGO` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `JaskaGO/Capcut_Installer_Intel_M1.dmg` / `DMG` / `12,031,776` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `golang, swift` / `osascript, keychain, wallet, launchd, quarantine_strip, browser_notes, admin_privesc` |
| 本地解包实体路径 | [Capcut_Installer_Intel_M1.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f38a29d96eee9655/Capcut_Installer_Intel_M1.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f38a29d96eee9655\Capcut_Installer_Intel_M1.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [JaskaGO.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/JaskaGO.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JaskaGO.zip`) |
| 挂载主事件档案 | [[[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案]] |

## 2. 实际攻击手法与静态逆向实证

- **7/7 全行为命中实证**：在未挂载执行的前提下，静态直接检出 `Keychain json:"keychain"`、`BasePath`、`Profiles`、`KeychainsRunAtLoad` 等完整 Go 结构体符号与 `osascript`、隔离属性剥离、提权等全链条原语。
- **高频视频剪辑工具搜索投毒场景**：以 `Capcut_Installer_Intel_M1.dmg` 诱导普通创作者与办公人员绕过 Gatekeeper 右键打开，代表 2024–2026 年 macOS 假软件 DMG 窃密最典型的社会工程入口。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_software_dmg_installer, macos_osascript_pwd_and_sudo_privesc`
  - 诱导/胁迫机制：`fake_capcut_intel_m1_installer_gatekeeper_bypass_lure`
  - 规避与对抗特征：`golang_plus_swift_hybrid_12mb_dmg, quarantine_xattr_strip_and_launchagents_runatload`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：针对未由字节跳动官方签名的 `Capcut_Installer*.dmg` 且内含 Go 结构体 `Keychain/Profiles` + `osascript` + `RunAtLoad` 静态秒级定性。
  - **HSDR（高敏行为识别）**：阻断挂载 DMG 内无签名安装器执行 `xattr` 剥离、`sudo` 提权弹窗及批量读取 Keychain 与浏览器配置文件。
  - **page-tagger / 3B-Agent**：识别假冒 CapCut 安装引导页的“右键打开/终端运行”绕过话术及随后弹出的伪系统密码框。
