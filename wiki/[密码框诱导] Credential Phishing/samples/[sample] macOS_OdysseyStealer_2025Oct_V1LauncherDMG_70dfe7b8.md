---
title: "[sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）"
category: 密码框诱导
platform: macOS/DMG
family: Odyssey
sha256: 70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47
archive_sha256: dfb3d542734b038c7cd58a5046fc3e4331bb7fff21d23a6f7f501ca510d8bae7
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\70dfe7b8c2b45016\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_launcher_dmg
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - generic_launcher_dmg_gatekeeper_bypass_lure
evasion_techniques:
  - 285kb_minimal_odyssey_v1_dmg
  - generic_launcher_filename_reuse
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）

> **一句话画像**：**2025-10-13** 捕获的 **`OdysseyStealer v1`** 实样 **`Launcher.dmg`**（284.8 KB 无公证 DMG）：与 Wave 30 捕获的 `Odyssey` 169 KB 极简 C++ Universal Fat 内核（`59c00aab`）精准印证外层 285 KB 轻型 DMG 容器包裹 169 KB 剥离 C++ 双架构窃密体的工业化封装比例，面向搜索广告与 ClickFix 渠道批量分发。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Odyssey` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Launcher.dmg` / `2025-10-13` / `284,770` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macOS, OdysseyStealer, v1` |
| 本地解包实体路径 | [70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70dfe7b8c2b45016/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\70dfe7b8c2b45016\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg`) |
| 本地加密归档包（密码 `infected`） | [70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **精准匹配“285 KB 外层 DMG -> 169 KB 双架构核心”的工业封装模型**：并与同批 `PoseidonStealer` `Launcher.dmg`（`82bda195`，325 KB）共用相同文件名 `Launcher.dmg`，反映俄罗斯语系 macOS MaaS 生态高度趋同的构建模板。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_launcher_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_launcher_dmg_gatekeeper_bypass_lure`
  - 规避与对抗特征：`285kb_minimal_odyssey_v1_dmg, generic_launcher_filename_reuse`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证、不足 500 KB 且命名为 `Launcher.dmg` 的下载镜像。
  - **HSDR（高敏行为识别）**：阻断镜像内双架构无明文载荷在运行期弹出系统密码框并读取钥匙串与浏览器凭据。
