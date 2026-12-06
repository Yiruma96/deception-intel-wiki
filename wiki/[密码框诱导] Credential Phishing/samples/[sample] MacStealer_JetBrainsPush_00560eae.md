---
title: "[sample] MacStealer_JetBrainsPush_00560eae（冒充io.jetbrains.push开发者工具的848KB全加密Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-DevTarget
sha256: 00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa
archive_sha256: 55080940a9d08beeb13f25bccda49ee9f3763c80ac2db35e85a50363327ab160
first_seen: Historical/LocalPool
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["jetbrains_developer_tool_impersonation"]
evasion_techniques: ["universal_fat_binary", "adhoc_spoofed_jetbrains_id", "compile_time_string_encryption"]
solvable_layers: ["HSDR", "SG"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DevTarget]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_JetBrainsPush_00560eae（冒充io.jetbrains.push开发者工具的848KB全加密Universal Fat窃密载荷）

> **一句话核心结论**：面向 macOS 开发者的 848 KB Universal Fat 窃密二进制，在 Ad-Hoc 临时签名中伪造知名 IDE 厂商标识 `io.jetbrains.push` 却无任何 JetBrains 合法证书链，静态字符串全面加密以对抗静态扫描。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa` |
| 归档包 SHA-256 / 体积 | `55080940a9d08beeb13f25bccda49ee9f3763c80ac2db35e85a50363327ab160` / `848,029` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **MacStealer-DevTarget** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内核心路径 | `00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=io.jetbrains.push`) |
| 静态命中行为特征 | `encrypted_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infected`） | [00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **开发者生态精准冒名**：CodeDirectory 标识符刻意填报为 `io.jetbrains.push`，但签名标志位呈 Ad-Hoc 临时签名（`adhoc=True`，`certs=[]`），与 JetBrains 官方公证签发证书形成绝对矛盾。
- **全字符串编译期加密**：848,029 字节双架构 C++ 二进制仅暴露 `CoreFoundation`、`libSystem.B.dylib` 与 `libc++.1.dylib`，静态常规窃密特征串命中数为 0，属于典型编译期混淆/加密壳 macOS 窃密器。
- **端侧防御意义**：印证“品牌标识声明 ≠ 合法签发链”——在 `SG` 层只需核验 `io.jetbrains.*` 等高价值开发者/系统前缀与 TeamID 绑定表即可零误报识别伪冒，同时在 `HSDR` 层拦截其运行期密码框与钥匙串访问。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `io.jetbrains.*` 品牌前缀与 Ad-Hoc 零证书状态强冲突（身份伪冒） | **直接命中** |
| `HSDR` | 运行期解密触发假系统密码弹窗或扫描浏览器/SSH/钥匙串凭据时硬拦截 | **核心拦截层** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`jetbrains_developer_tool_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_spoofed_jetbrains_id`, `compile_time_string_encryption`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`
