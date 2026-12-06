---
title: "[sample] macOS_ObsidianPhishing_2024Sep_FabricatedV210DMG_46ed397a（2024-09-09 同日并行投毒Obsidian_v.2.10.dmg：5.03MB无公证DMG虚构超前大版本号诱骗老用户抢先升级窃密）"
category: 密码框诱导
platform: macOS/DMG
family: Obsidian-Phishing-DMG
sha256: 46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670
archive_sha256: b14adcaf275b2298ff27c1db1cb8884744d3a560b7018b52a39847b27b79cbad
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\46ed397a3907971f\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_developer_pkm_app_dmg
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - fabricated_obsidian_v2_10_early_upgrade_lure
evasion_techniques:
  - 5_03mb_unsigned_obsidian_dmg
  - ab_testing_v1_7_vs_v2_10_same_day_campaign
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_ObsidianPhishing_2024Sep_FabricatedV210DMG_46ed397a（2024-09-09 同日并行投毒Obsidian_v.2.10.dmg：5.03MB无公证DMG虚构超前大版本号诱骗老用户抢先升级窃密）

> **一句话画像**：**2024-09-09** 与 `Obsidian_v.1.7`（`2d52d65e`）**同日并行投放**的 A/B 测试姐妹实样 **`Obsidian_v.2.10.dmg`**（5.03 MB 无公证 DMG）：刻意编造尚不存在的超前大版本号 `v2.10`（同期官方最新仅 `v1.6/1.7`）吸引老用户抢先下载升级，挂载运行后直接触发凭据与钱包窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Obsidian-Phishing-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Obsidian_v.2.10.dmg` / `2024-09-09` / `5,032,880` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macos, obsidian_phishing` |
| 本地解包实体路径 | [46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/46ed397a3907971f/46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\46ed397a3907971f\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg`) |
| 本地加密归档包（密码 `infected`） | [46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **同日双版本并行投放实证（4.27 MB `v1.7` vs 5.03 MB `v2.10`）**：直观呈现黑产针对同一款开发软件同时测试“贴近真实版本”与“虚构重磅大版本”两套诱饵的工业化获客手法。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_developer_pkm_app_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`fabricated_obsidian_v2_10_early_upgrade_lure`
  - 规避与对抗特征：`5_03mb_unsigned_obsidian_dmg, ab_testing_v1_7_vs_v2_10_same_day_campaign`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断无 `Dynalist Inc.` 官方公证的 `Obsidian_v.2.10.dmg`。
  - **HSDR（高敏行为识别）**：拦截运行后非授权密码窗弹出与敏感配置打包外传。
  - **page-tagger / 3B-Agent**：在克隆升级页拦截虚假大版本更新诱导。
