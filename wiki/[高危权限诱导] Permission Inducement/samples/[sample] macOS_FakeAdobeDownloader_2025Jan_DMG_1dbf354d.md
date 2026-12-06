---
title: "[sample] macOS_FakeAdobeDownloader_2025Jan_DMG_1dbf354d（2025-01-20 仿Adobe官方下载器Adobe.Downloader.dmg：3.34MB无公证DMG诱骗设计创意人员绕过Gatekeeper）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeAdobe-DMG
sha256: 1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813
archive_sha256: 115d48dca6d3febbb57c4deec63aef5376842ba6d99b03cfaf2a5d2db5d8af55
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1dbf354dc194aebd\1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_creative_software_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - adobe_creative_cloud_downloader_lure
evasion_techniques:
  - 3_34mb_unsigned_adobe_downloader_dmg
  - creative_designer_search_ad_targeting
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_FakeAdobeDownloader_2025Jan_DMG_1dbf354d（2025-01-20 仿Adobe官方下载器Adobe.Downloader.dmg：3.34MB无公证DMG诱骗设计创意人员绕过Gatekeeper）

> **一句话画像**：**2025-01-20** 捕获的设计软件仿冒实样 **`Adobe.Downloader.dmg`**（3.34 MB 无公证 DMG）：瞄准 Mac 核心用户群（设计师/剪辑师/营销团队），以“Adobe 创意云下载器”名义借搜索广告与破解站点投放，与同波 `Adobe Illustrator 2022 v26.1.0.185_x64_2022.dmg`（`60792845`）共同实证 Adobe 全家桶在 macOS 投毒中的高占比。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeAdobe-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Adobe.Downloader.dmg` / `2025-01-20` / `3,341,846` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1dbf354dc194aebd/1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1dbf354dc194aebd\1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.dmg`) |
| 本地加密归档包（密码 `infected`） | [1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1dbf354dc194aebdeafd96f329963297a856df2a83b3113e14c29d92a4018813.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **无 `Adobe Inc.` 官方公证直接定性**：所有正版 Adobe Creative Cloud 下载器均携带严格公证的 `Adobe Inc.` 签名链，3.34 MB 无公证 DMG 为典型高危仿冒壳。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_creative_software_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`adobe_creative_cloud_downloader_lure`
  - 规避与对抗特征：`3_34mb_unsigned_adobe_downloader_dmg, creative_designer_search_ad_targeting`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无 `Adobe Inc.` 官方公证的 `Adobe*.dmg` 外部下载镜像。
  - **HSDR（高敏行为识别）**：阻断挂载后发起的管理员密码弹窗、隔离剥离与浏览器/钥匙串窃取。
  - **3B-Agent**：对非 `adobe.com` 下载站点的 Adobe 下载器诱骗给出提示。
