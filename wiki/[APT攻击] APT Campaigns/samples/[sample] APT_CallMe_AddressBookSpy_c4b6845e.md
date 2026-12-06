---
title: "[sample] APT_CallMe_AddressBookSpy_c4b6845e（44KB定向macOS间谍载荷直连AddressBook与Security框架窃取通讯录与凭据）"
category: APT攻击
platform: macOS
family: OSX.CallMe
sha256: c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7
archive_sha256: 0fcb4a0ba5893a4ed65a3167dec3d3a830767dbf55dd27426bd65d3a58b9a2e7
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CallMe.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CallMe.zip"
attack_surface: ["macos_apt_implant", "macos_contacts_and_credential_theft"]
coercion_mechanisms: ["spear_phish_document_delivery"]
evasion_techniques: ["compact_44kb_native_spyware", "direct_addressbook_and_security_framework_linking", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.CallMe]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_CallMe_AddressBookSpy_c4b6845e（44KB定向macOS间谍载荷直连AddressBook与Security框架窃取通讯录与凭据）

> **一句话核心结论**：真实 Objective-See `CallMe.zip` 实测定向间谍载荷（`c4b6845e50fd`，仅 44 KB），链接 `AddressBook.framework` 与 `Security.framework`，专门在针对特定群体鱼叉渗透中静默导出本地通讯录社交图谱并持久化驻留。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7` |
| 归档包 SHA-256 / 体积 | `0fcb4a0ba5893a4ed65a3167dec3d3a830767dbf55dd27426bd65d3a58b9a2e7` / `44,382` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.CallMe** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |
| 归档内核心路径 | `CallMe/CallMe` |
| Mach-O 架构 / 签名链 | `Mach-O` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [CallMe.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CallMe.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CallMe.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **小体积精准定向情报收割**：仅 44,382 字节无签名 Mach-O 精准链接通讯录与安全凭据框架，命中 `browser_or_wallet_theft` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_contacts_and_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`spear_phish_document_delivery`
- **对抗规避手法（`evasion_techniques`）**：`compact_44kb_native_spyware`, `direct_addressbook_and_security_framework_linking`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
