---
title: "[sample] macOS_MacSync_2026Apr_2MBArchiveStealer_23026395（2026-04-23 MacSync 2.03MB压缩归档实样：绕开DMG查杀以ZIP容器投递多阶段macOS密码与钱包窃密载荷）"
category: 密码框诱导
platform: macOS/Archive
family: MacSync
sha256: 2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e
archive_sha256: 98f986abbaa854f8e8e9c2a33c61a68373b2212238683af8049ba5eacacd0903
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2302639595cb41ec\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_zip_archive_stealer_delivery
  - macos_keychain_and_wallet_theft
coercion_mechanisms:
  - zip_extracted_app_or_script_double_click_lure
evasion_techniques:
  - 2_03mb_zip_delivery_bypasses_dmg_rules
  - april2026_macsync_campaign_lineage
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_MacSync_2026Apr_2MBArchiveStealer_23026395（2026-04-23 MacSync 2.03MB压缩归档实样：绕开DMG查杀以ZIP容器投递多阶段macOS密码与钱包窃密载荷）

> **一句话画像**：**2026-04-23** 捕获的 **`MacSync`** 2.03 MB ZIP 归档投放实样（`2302639595cb`）：与同年 9 月的 `Wavel.dmg`（`8c5586bd`）与 `stage3` AppleScript（`40392d80`）串联出 **2026 年全年 `MacSync` 从 ZIP 归档 -> 定制 DMG -> 单按钮 FDA 强迫与硬件钱包替换的演进轨迹**，证实该家族持续多载体规避端侧单一格式监控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Archive` / `MacSync` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `d6ee79d12ccb3b74179e0b70ea9a826eed12031146b789b0b7c60b8536d683df.zip` / `2026-04-23` / `2,030,023` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `macsync, zip` |
| 本地解包实体路径 | [2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2302639595cb41ec/2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2302639595cb41ec\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`) |
| 本地加密归档包（密码 `infected`） | [2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **ZIP 与 DMG 双载体并行投递**：通过原生 macOS 归档实用工具双击自动解压 `.zip`，降低用户挂载磁盘映像的额外步骤摩擦。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_zip_archive_stealer_delivery, macos_keychain_and_wallet_theft`
  - 诱导/胁迫机制：`zip_extracted_app_or_script_double_click_lure`
  - 规避与对抗特征：`2_03mb_zip_delivery_bypasses_dmg_rules, april2026_macsync_campaign_lineage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对下载来源的 `.zip` 解压产物同步执行与 `.dmg` 同等强度的公证签名与 AppleScript/Mach-O 静态审计。
  - **HSDR（高敏行为识别）**：拦截解压后无公证二进制/脚本发起的密码弹窗、全盘访问诱导及钥匙串外传。
