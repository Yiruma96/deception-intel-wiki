---
title: "[sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey Universal Fat明文暴露chrome_masterpass与telegram符号）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b
first_seen: 2026-10-19
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\074062fdc2db8eb3\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip"
attack_surface: ["macos_native_stealer_binary", "macos_browser_credential_theft", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["fake_chrome_binary_masquerade"]
evasion_techniques: ["universal_fat_binary", "adhoc_commandbuild_codesign", "runtime_popen_system_exec"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Odyssey]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey Universal Fat明文暴露chrome_masterpass与telegram符号）

> **一句话核心结论**：2026-10-19 捕获的 Odyssey 窃密器（408 KB Universal Fat，伪装文件名 `chrome`，Ad-Hoc `commandbuild-5555...`），在二进制符号表中罕见明文保留 C++ 函数名 `chrome_masterpass` 与 `telegram`，直接实证其窃取 Chrome 主密钥与 Telegram 会话的内部模块结构。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b` |
| 威胁家族 / 平台 | **Odyssey** / macOS |
| 捕获日期（MalwareBazaar） | `2026-10-19` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `chrome` / `408,368` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=commandbuild-55554944915f0f69d4b1307c9084938e887bed04` |
| 本地样本实体路径 | [074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/074062fdc2db8eb3/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\074062fdc2db8eb3\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho`) |
| 本地加密归档包（密码 `infected`） | [074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **未裁剪 C++ 符号直接定罪**：Mach-O Universal Fat 符号表清晰露出 `7chrome_masterpassRKNSt3__112basic_string...`（Chrome 钥匙串主密码解密模块）与 `telegramRKNSt3__112basic_string...`（Telegram 会话抓取模块），并调用 `_popen`/`_system`。
- **伪装浏览器进程名**：可执行体命名为 `chrome` 但仅为 Ad-Hoc 临时签名（`commandbuild-55554944915f...`，无 Google LLC 证书），与真实 Google Chrome 形成绝对冲突。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非 Google 签名的 `chrome` 二进制静态暴露 `chrome_masterpass` + `telegram` + `_popen`/`_system` 符号 | **直接命中** |
| `HSDR` | 监测伪 `chrome` 进程执行 `osascript` 密码框与访问 Chrome Safe Storage 钥匙串项 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_binary_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_commandbuild_codesign`, `runtime_popen_system_exec`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
