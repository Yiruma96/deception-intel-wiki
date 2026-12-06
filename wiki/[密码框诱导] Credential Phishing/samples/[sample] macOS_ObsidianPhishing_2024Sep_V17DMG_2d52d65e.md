---
title: "[sample] macOS_ObsidianPhishing_2024Sep_V17DMG_2d52d65e（2024-09-09 假冒知识库神器Obsidian_v.1.7.malware.dmg：4.27MB无公证DMG精准瞄准科研与研发人员窃取本地笔记与密码）"
category: 密码框诱导
platform: macOS/DMG
family: Obsidian-Phishing-DMG
sha256: 2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4
archive_sha256: a757d7a5192f90c316a53c735a459b4565bf64617de74b1b9945ad83ad95a66d
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d52d65e91ead764\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_developer_pkm_app_dmg
  - researcher_notes_and_credential_theft
coercion_mechanisms:
  - obsidian_v1_7_release_search_ad_lure
evasion_techniques:
  - 4_27mb_unsigned_obsidian_dmg
  - parallel_v1_7_and_v2_10_version_lure_campaign
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_ObsidianPhishing_2024Sep_V17DMG_2d52d65e（2024-09-09 假冒知识库神器Obsidian_v.1.7.malware.dmg：4.27MB无公证DMG精准瞄准科研与研发人员窃取本地笔记与密码）

> **一句话画像**：**2024-09-09** 捕获的精准瞄准科研、安全与软件研发人群的投毒实样 **`Obsidian_v.1.7.malware.dmg`**（4.27 MB 无公证 DMG，标签 `obsidian_phishing`）：正版 Obsidian 桌面端基于 Electron 框架且由 `Dynalist Inc.` 官方公证、体积逾 120 MB，攻击者借搜索广告与克隆官网投放仅 4.27 MB 的无公证假镜像（同日并投放 `Obsidian_v.2.10.dmg` `46ed397a`），一举窃取技术人员的钥匙串、SSH 密钥、加密钱包及敏感 Markdown 知识库。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Obsidian-Phishing-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Obsidian_v.1.7.malware.dmg` / `2024-09-09` / `4,270,094` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macos, obsidian_phishing` |
| 本地解包实体路径 | [2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2d52d65e91ead764/2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d52d65e91ead764\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg`) |
| 本地加密归档包（密码 `infected`） | [2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **高度贴合科研与研发终端防护场景**：技术人员高度依赖 Obsidian 等本地知识库工具，且经常存放系统凭证、API Token 与研究资料，该实样极具华为研发网终端防诱骗示范意义。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_developer_pkm_app_dmg, researcher_notes_and_credential_theft`
  - 诱导/胁迫机制：`obsidian_v1_7_release_search_ad_lure`
  - 规避与对抗特征：`4_27mb_unsigned_obsidian_dmg, parallel_v1_7_and_v2_10_version_lure_campaign`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：研发常用工具签名白名单库直接检出缺失 `Dynalist Inc.` 官方公证且不足正版 5% 体积的假 `Obsidian*.dmg`。
  - **HSDR（高敏行为识别）**：拦截挂载后触发的假系统密码窗及跨目录读取 Keychain、SSH 与浏览器数据。
  - **page-tagger / 3B-Agent**：在高仿 `obsidian.md` 搜索广告钓鱼下载页前置阻断。
