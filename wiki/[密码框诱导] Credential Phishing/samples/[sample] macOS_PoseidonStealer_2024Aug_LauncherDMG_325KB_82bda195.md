---
title: "[sample] macOS_PoseidonStealer_2024Aug_LauncherDMG_325KB_82bda195（2024-08-24 PoseidonStealer 325KB极简Launcher.dmg实样：与Odyssey共享Launcher.dmg通用壳模板窃密）"
category: 密码框诱导
platform: macOS/DMG
family: Poseidon
sha256: 82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393
archive_sha256: 0a1c837c6dc8602080ce716ac6643997af37e18f2909084bb7c90a387a745b3b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82bda195fd4b7dff\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_launcher_dmg
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - generic_launcher_dmg_right_click_bypass_lure
evasion_techniques:
  - 325kb_minimal_unsigned_poseidon_dmg
  - cross_family_launcher_dmg_template_reuse
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_PoseidonStealer_2024Aug_LauncherDMG_325KB_82bda195（2024-08-24 PoseidonStealer 325KB极简Launcher.dmg实样：与Odyssey共享Launcher.dmg通用壳模板窃密）

> **一句话画像**：**2024-08-24** 捕获的 **`PoseidonStealer`** 轻量实样 **`Launcher.dmg`**（324.8 KB 无公证 DMG）：与 Wave 34 捕获的 2025-10 `OdysseyStealer` `Launcher.dmg`（`70dfe7b8`，285 KB）呈现几乎相同的体积区间与完全一致的通用交付名，印证同源俄语系 macOS 窃密器生态跨家族、跨年度复用轻量化 `Launcher.dmg` 外壳。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Launcher.dmg` / `2024-08-24` / `324,761` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, PoseidonStealer` |
| 本地解包实体路径 | [82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/82bda195fd4b7dff/82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82bda195fd4b7dff\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg`) |
| 本地加密归档包（密码 `infected`） | [82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]] |

## 2. 实际攻击手法与静态逆向实证

- **跨家族 300 KB 级 `Launcher.dmg` 共性实证**：支撑 `SG` 建立针对外部下载无公证 `< 500 KB` 通用名 DMG 的高召回、低误报统一拦截基线。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_launcher_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_launcher_dmg_right_click_bypass_lure`
  - 规避与对抗特征：`325kb_minimal_unsigned_poseidon_dmg, cross_family_launcher_dmg_template_reuse`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证且体积仅 325 KB 的外部下载 `Launcher.dmg`。
  - **HSDR（高敏行为识别）**：拦截运行期假密码框循环校验与钥匙串/浏览器/钱包外传。
