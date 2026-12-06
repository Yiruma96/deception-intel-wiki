---
title: "[sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeUtility-DMG
sha256: 1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b
archive_sha256: 472ef7c6529a682d867c7715e40e231a9f5a96a3b3ab82ffc51523f3a0ec6762
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1162e11df8106c6f\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_utility_dmg_installer
  - macos_search_ad_malvertising_drop
coercion_mechanisms:
  - popular_the_unarchiver_mac_tool_lure
evasion_techniques:
  - 906kb_unsigned_utility_dmg
  - search_engine_seo_malvertising_distribution
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）

> **一句话画像**：**2024-07-29** 捕获的 Mac 装机刚需工具仿冒实样 **`TheUnarchiver.dmg`**（906.2 KB 无公证 DMG）：精准仿冒 Mac 用户解压 RAR/7z 最高频下载的经典工具 **The Unarchiver**（正版由 `MacPaw Inc.` 公证且体积逾 20 MB），借搜索引擎竞价广告或伪下载站诱导新装机用户挂载运行并授予高敏权限与开机密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeUtility-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `TheUnarchiver.dmg` / `2024-07-29` / `906,244` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1162e11df8106c6f/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1162e11df8106c6f\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg`) |
| 本地加密归档包（密码 `infected`） | [1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip`) |
| 挂载主事件档案 | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **高频装机刚需工具矩阵补齐**：与本库 `CleanMyMac.dmg`（`Cthulhu`）、`Capcut_Installer_Intel_M1.dmg`（`JaskaGO`）、`ChatGPT_Atlas.dmg`（`AMOS`）、`Google_Chrome_7.26.2.dmg` 共同完整覆盖 macOS 清理/剪辑/AI/浏览器/解压五大刚需搜索投毒场景。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_utility_dmg_installer, macos_search_ad_malvertising_drop`
  - 诱导/胁迫机制：`popular_the_unarchiver_mac_tool_lure`
  - 规避与对抗特征：`906kb_unsigned_utility_dmg, search_engine_seo_malvertising_distribution`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：热门 Mac 工具官网签名白名单库直接检出缺失 `MacPaw` 官方公证且不足 1 MB 的伪 `TheUnarchiver.dmg`。
  - **HSDR（高敏行为识别）**：拦截假解压工具弹出密码窗或跨目录扫描浏览器/钱包文件。
  - **3B-Agent**：针对搜索广告仿冒下载站与 DMG 绕过指引图及时拦截。
