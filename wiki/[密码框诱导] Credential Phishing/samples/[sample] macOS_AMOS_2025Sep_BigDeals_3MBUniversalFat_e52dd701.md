---
title: "[sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701（2025-09-05 AMOS 3.28MB膨胀双架构实样update：Ad-Hoc伪装电商促销名bigdeals+全量隐藏明文C++窃密）"
category: 密码框诱导
platform: macOS/Mach-O
family: AMOS
sha256: e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350
archive_sha256: 20050fe2d1197b1df488a1381b5cd6f692f45acbe1087c092fb0ca8aca1638fb
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e52dd70113d1c6eb\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_credential_and_keychain_stealer
  - macos_bloated_universal_fat_binary
coercion_mechanisms:
  - fake_update_and_bigdeals_promo_camouflage
evasion_techniques:
  - 3_28mb_bloated_cpp_universal_fat
  - adhoc_codesign_bigdeals_zero_cleartext
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701（2025-09-05 AMOS 3.28MB膨胀双架构实样update：Ad-Hoc伪装电商促销名bigdeals+全量隐藏明文C++窃密）

> **一句话画像**：**2025-09-05** 捕获的 **3.28 MB 膨胀型 `AmosStealer` Universal Fat C++ 实样** `update`（`adhoc=True`，内部代码签名 ID 伪装为电商/折扣风格词 **`bigdeals`**）：体量较同月常规 479 KB 变体膨胀近 7 倍且静态明文关键词彻底清零，凸显攻击者通过动态调整体积与签名 ID 对抗基于哈希与固定体积区间的静态查杀。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `update` / `2025-09-05` / `3,278,568` 字节 |
| 形态 / 签名链 / CodeSign ID | `Universal Fat` / `Ad-Hoc 临时签名` / `bigdeals` |
| MalwareBazaar 情报标签 | `AmosStealer, InfoStealer, macho, macOS` |
| 本地解包实体路径 | [e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e52dd70113d1c6eb/e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e52dd70113d1c6eb\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho`) |
| 本地加密归档包（密码 `infected`） | [e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **同一家族 7 倍体积跨度实证（479 KB -> 3.28 MB -> Wave 30 5.10 MB）**：实证 AMOS 商业后台支持按客户配置灵活填充体积与自定义 Ad-Hoc CodeSign ID（`setup` / `bigdeals` / `kext-tool-2.0.177`）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_bloated_universal_fat_binary`
  - 诱导/胁迫机制：`fake_update_and_bigdeals_promo_camouflage`
  - 规避与对抗特征：`3_28mb_bloated_cpp_universal_fat, adhoc_codesign_bigdeals_zero_cleartext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对外部下载无开发者公证、却以 `update` 等高风险更新词命名的 Ad-Hoc Universal Fat 载荷实施强阻断。
  - **HSDR（高敏行为识别）**：依靠运行时高敏行为链（假密码框 + 钥匙串/浏览器打包）免疫静态体积与名称变形。
