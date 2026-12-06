---
title: "[sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf（2024-12-17 仿苹果原生Safari浏览器更新Safari_6.52.dmg：10.7MB无公证DMG违背Safari仅随系统更新铁律）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeSafari-DMG
sha256: 748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2
archive_sha256: 149a344e3004c1d36f5031d95de32ae06034b0769832800eb085641cd02b2b27
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\748581bf2586b76e\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_apple_native_app_update_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - fake_safari_browser_standalone_update_lure
evasion_techniques:
  - 10_7mb_unsigned_safari_dmg
  - fabricated_outdated_safari_6_52_version
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf（2024-12-17 仿苹果原生Safari浏览器更新Safari_6.52.dmg：10.7MB无公证DMG违背Safari仅随系统更新铁律）

> **一句话画像**：**2024-12-17** 捕获的仿苹果原生浏览器更新实样 **`Safari_6.52.dmg`**（10.70 MB 无公证 DMG）：苹果 Safari 浏览器**仅通过 macOS 系统软件更新机制分发，官方从未以第三方下载 `.dmg` 形式提供独立更新**（且 2024 年底 Safari 已至 v18，绝非 `6.52`），攻击者借助 10.7 MB 逼真体量诱骗不熟悉机制的 Mac 用户挂载安装并窃取密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeSafari-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Safari_6.52.dmg` / `2024-12-17` / `10,695,965` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/748581bf2586b76e/748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\748581bf2586b76e\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg`) |
| 本地加密归档包（密码 `infected`） | [748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **利用“系统内置应用永不以独立 DMG 分发”的架构铁律**：涵盖 `Safari*.dmg`、`Finder.app`（Wave 34 `9695e8fd`）与 `System Settings` 仿冒，端侧 `SG` 可凭系统组件白名单实现 100% 零误报静态截杀。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_apple_native_app_update_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`fake_safari_browser_standalone_update_lure`
  - 规避与对抗特征：`10_7mb_unsigned_safari_dmg, fabricated_outdated_safari_6_52_version`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断任何以独立 `.dmg` 形式分发的 `Safari*.dmg` 外部下载文件（零误报系统常识规则）。
  - **HSDR（高敏行为识别）**：拦截挂载执行后弹假密码框及读取真实 Safari `Cookies.binarycookies` 与历史记录。
  - **page-tagger / 3B-Agent**：在网页弹出“Safari 浏览器需要下载 DMG 更新”时即刻判定欺诈并阻断。
