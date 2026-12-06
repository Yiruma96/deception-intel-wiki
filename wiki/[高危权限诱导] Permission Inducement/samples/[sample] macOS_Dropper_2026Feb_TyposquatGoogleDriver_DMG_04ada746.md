---
title: "[sample] macOS_Dropper_2026Feb_TyposquatGoogleDriver_DMG_04ada746（2026-02-09 拼写仿冒谷歌云盘GoogleDriver.dmg实样：663KB无公证DMG借单字母形似词诱骗安装投放木马）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeGoogleDrive-DMG
sha256: 04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2
archive_sha256: ab4c1fbef8c9f0ad971a63aec5154bdb53adf56532683a71f636dce71d595fdb
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\04ada74617075ff5\04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_typosquat_brand_dmg_dropper
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - typosquatted_google_driver_cloud_sync_lure
evasion_techniques:
  - single_letter_typosquat_googledriver_dmg
  - 663kb_unsigned_dmg_dropper
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Google搜索恶意广告仿冒AnyDesk TeamViewer与Zoom投递FakeBat加载器.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_Dropper_2026Feb_TyposquatGoogleDriver_DMG_04ada746（2026-02-09 拼写仿冒谷歌云盘GoogleDriver.dmg实样：663KB无公证DMG借单字母形似词诱骗安装投放木马）

> **一句话画像**：**2026-02-09** 捕获的云办公品牌拼写仿冒实样 **`GoogleDriver.dmg`**（662.6 KB 无公证 DMG）：仅在 `GoogleDrive` 末尾多加一个字母 `r` 构造视觉高度相似的 `GoogleDriver`，体积仅 663 KB（正版 Google Drive macOS 安装包逾 150 MB 且由 `Google LLC` 官方公证），用于通过伪造共享文档或搜索广告诱骗企业 Mac 员工挂载执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeGoogleDrive-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `GoogleDriver.dmg` / `2026-02-09` / `662,603` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, dropper, macos` |
| 本地解包实体路径 | [04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/04ada74617075ff5/04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\04ada74617075ff5\04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.dmg`) |
| 本地加密归档包（密码 `infected`） | [04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\04ada74617075ff5a74fc99bab3d82e992e8b846b2bc94a80234076f6d8ee5a2.zip`) |
| 挂载主事件档案 | [[[事件] Google搜索恶意广告仿冒AnyDesk TeamViewer与Zoom投递FakeBat加载器]] |

## 2. 实际攻击手法与静态逆向实证

- **编辑距离 = 1 的跨平台品牌仿冒实证**：与本库 Android 侧 `googie.comhm.carier`（Wave 27）及同波 TradingView 仿冒 `tradlngvlew[.]com`（`8bfdd239`）一致，凸显头部品牌模糊编辑距离（Edit Distance ≤ 2）+ 官方签名强校验的跨端通用防御价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_typosquat_brand_dmg_dropper, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`typosquatted_google_driver_cloud_sync_lure`
  - 规避与对抗特征：`single_letter_typosquat_googledriver_dmg, 663kb_unsigned_dmg_dropper`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对与头部品牌（`Google Drive` 等）编辑距离 ≤ 2 且无官方公证、体积不足正版 1% 的 DMG 直接静态截断。
  - **HSDR（高敏行为识别）**：拦截挂载执行后的后台落盘与凭据窃密。
  - **3B-Agent**：识破“查看共享云盘文件需先安装 `GoogleDriver.dmg`”诱导话术。
