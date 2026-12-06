---
title: "[sample] MacLoader_SignedOkanAtakol_06c74829（有效Apple开发者签名绕过Gatekeeper并清除隔离标志拉取二阶段载荷）"
category: 密码框诱导
platform: macOS
family: SignedMacLoader
sha256: 06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e
archive_sha256: ed71f093289696ab1af2a531ecf9e2e68f15273538f51ae39ffd51be53de27f3
first_seen: Historical/LocalPool
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip"
attack_surface: ["macos_signed_loader_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["valid_developer_id_trust_exploitation", "runtime_helper_name_camouflage"]
evasion_techniques: ["valid_apple_developer_id_cert", "universal_fat_binary", "quarantine_xattr_removal", "remote_stage2_curl_fetch"]
solvable_layers: ["HSDR", "SG", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, SignedMacLoader]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacLoader_SignedOkanAtakol_06c74829（有效Apple开发者签名绕过Gatekeeper并清除隔离标志拉取二阶段载荷）

> **一句话核心结论**：76 KB Universal Fat macOS 载荷，持有真实有效苹果开发者签名 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 与伪装标识 `co.runtime.helper.b3f9a2`，直接绕过 Gatekeeper 校验后清除隔离属性并从 `gatemaden[.]space` 拉取二阶段窃密与假密码弹窗载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e` |
| 归档包 SHA-256 / 体积 | `ed71f093289696ab1af2a531ecf9e2e68f15273538f51ae39ffd51be53de27f3` / `76,440` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **SignedMacLoader** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内核心路径 | `06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.macho` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` (`id=co.runtime.helper.b3f9a2`) |
| 静态命中行为特征 | `quarantine_bypass, remote_stage_fetch` |
| 本地实体归档路径（密码 `infected`） | [06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\06c74829d8eee3c47e17d01c41361d314f12277d899cc9dfa789fe767c03693e.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **真实开发者证书签发绕过 Gatekeeper**：代码签名段完整携带 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 合法开发者证书，Bundle/CodeDirectory 标识伪装为系统辅助组件 `co.runtime.helper.b3f9a2`，规避普通用户双击时的未公证拦截。
- **轻量化 Universal Fat 下载器结构**：体积仅 76,440 字节，覆盖 Intel 与 Apple Silicon 双架构，链接 `CFNetwork`、`Foundation` 与 `libc++`。
- **主动清除隔离标志与远程拉取**：静态检出 `quarantine_bypass`（移除 `com.apple.quarantine` 扩展属性）与硬编码拉取端点 `hxxps://gatemaden[.]space/curl/985683bd660c0c47c6be513a2d1f0a554d52d241714bb17fb18ab0d0f8cc2dc6`，表明其专职作为上游绕过 Gatekeeper 的一阶段壳，将高敏密码弹窗与钥匙串转储留在运行期二阶段执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 结合小体积 Universal Fat + 新注册/异常个人开发者证书 + 移除 `quarantine` + 硬编码 `/curl/<sha>` 端点判定高危 | **直接命中** |
| `HSDR` | 监测非系统进程执行 `xattr -d com.apple.quarantine` 并经 `curl`/CFNetwork 拉起后续 `osascript` 假密码框 | **直接命中** |
| `3B-Agent` | 阻断经假下载页落地后的二阶段假系统密码输入框交互 | **协同命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_loader_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`valid_developer_id_trust_exploitation`, `runtime_helper_name_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `universal_fat_binary`, `quarantine_xattr_removal`, `remote_stage2_curl_fetch`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`, `3B-Agent`
