---
title: "[sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e（2025-10-09 AMOS被黑站点nerwica[.]org投递update双架构实样：479KB C++ Universal Fat+Ad-Hoc setup签名）"
category: 密码框诱导
platform: macOS/Mach-O
family: AMOS
sha256: d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694
archive_sha256: e56f9e588453decc2b8d0e152d40698ab8f23976279dc9e2e83e16064e107bad
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d266c16e4cb401f0\d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_compromised_site_update_stealer
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - compromised_forum_nerwica_org_fake_update_lure
evasion_techniques:
  - 479kb_stripped_cpp_universal_fat
  - adhoc_codesign_setup_zero_cleartext
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e（2025-10-09 AMOS被黑站点nerwica[.]org投递update双架构实样：479KB C++ Universal Fat+Ad-Hoc setup签名）

> **一句话画像**：**2025-10-09** 捕获的经波兰语被黑健康论坛 `nerwica[.]org` 分发的 `AmosStealer` 实样 `update`（479.3 KB C++ Universal Fat，`adhoc=True`、`id=setup`）：完全脱去静态明文关键字，面向 Intel 与 Apple Silicon 双架构通过假浏览器/系统更新诱导运行窃取密码与加密钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `update` / `2025-10-09` / `479,320` 字节 |
| 形态 / 签名链 / CodeSign ID | `Universal Fat` / `Ad-Hoc 临时签名` / `setup` |
| MalwareBazaar 情报标签 | `AMOS, AmosStealer, macho, nerwica.org` |
| 本地解包实体路径 | [d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d266c16e4cb401f0/d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d266c16e4cb401f0\d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.macho`) |
| 本地加密归档包（密码 `infected`） | [d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **水坑站点分流无明文双架构载荷**：与前月 `e52dd701`（`2025-09-05`，3.28 MB `id=bigdeals`）共同展示 2025 年秋季 AMOS 服务端按次动态重编不同体积与 `id` 标识（`setup` vs `bigdeals`）的高频变体策略。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_compromised_site_update_stealer, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`compromised_forum_nerwica_org_fake_update_lure`
  - 规避与对抗特征：`479kb_stripped_cpp_universal_fat, adhoc_codesign_setup_zero_cleartext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断下载自未知/被黑域名的无公证 Ad-Hoc `setup` 双架构 C++ 可执行文件。
  - **HSDR（高敏行为识别）**：在运行期捕获其弹出密码框、校验 `dscl` 与窃取浏览器/钱包数据。
