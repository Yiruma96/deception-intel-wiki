---
title: "[sample] AMOS_ComAppleHelper_78642c46（2026-12-06 6.83MB伪造com.apple.helper标识+大块Base64密文段Universal Fat）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d
first_seen: 2026-12-06
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\78642c461ed5447a\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["apple_system_helper_id_masquerade"]
evasion_techniques: ["spoofed_com_apple_helper_adhoc_id", "large_base64_encrypted_payload_sections", "universal_fat_6mb_padding"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] AMOS_ComAppleHelper_78642c46（2026-12-06 6.83MB伪造com.apple.helper标识+大块Base64密文段Universal Fat）

> **一句话核心结论**：2026-12-06 最新 AMOS 原生二进制（6.83 MB Universal Fat），在 Ad-Hoc 临时签名中直接伪造苹果官方命名空间标识 `com.apple.helper`，主体内嵌大段高熵 Base64 加密载荷块规避静态明文规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d` |
| 威胁家族 / 平台 | **AMOS** / macOS |
| 捕获日期（MalwareBazaar） | `2026-12-06` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 原始样本名 / 体积 | `macho_78642c461ed5.bin` / `6,825,904` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=com.apple.helper` |
| 本地样本实体路径 | [78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/78642c461ed5447a/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\78642c461ed5447a\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho`) |
| 本地加密归档包（密码 `infected`） | [78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **苹果系统标识强伪冒**：CodeDirectory 标识符填报 `com.apple.helper` 却为 Ad-Hoc 临时签名（`adhoc=True`, `certs=[]`），链接 `CoreServices` 与 `libc++`。
- **大块 Base64 加密段对抗静态特征**：6.83 MB 载荷内密集分布大量高熵 Base64 密文块，将假密码弹窗脚本与外传配置推迟至运行期内存中解密执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `com.apple.*` 保留命名空间与 Ad-Hoc 零证书状态绝对矛盾 + 高熵密文块膨胀 | **直接命中** |
| `HSDR` | 运行期解密触发假系统密码弹窗及钥匙串/钱包遍历时实时阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_system_helper_id_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_helper_adhoc_id`, `large_base64_encrypted_payload_sections`, `universal_fat_6mb_padding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
