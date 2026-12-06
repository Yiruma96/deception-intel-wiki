---
title: "[sample] APT_SysJoker_TypesConfig_1a9a5c79（冒充types-config.ts的Universal Fat后门+Google Drive动态C2死信箱）"
category: APT攻击
platform: macOS
family: SysJoker
sha256: 1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac
archive_sha256: 34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da
first_seen: Historical/LocalPool
parent_event: "[[[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SysJoker.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SysJoker.zip"
attack_surface: ["macos_apt_implant", "macos_developer_supply_chain_lure"]
coercion_mechanisms: ["typescript_source_file_extension_camouflage"]
evasion_techniques: ["ts_extension_macho_camouflage", "universal_fat_adhoc_test_id", "google_drive_dead_drop_c2", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, SysJoker]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_SysJoker_TypesConfig_1a9a5c79（冒充types-config.ts的Universal Fat后门+Google Drive动态C2死信箱）

> **一句话核心结论**：真实 Objective-See `SysJoker.zip` 实测样本（`types-config.ts` `1a9a5c797777`，98 KB），将双架构 Universal Fat Mach-O 伪装成 TypeScript 配置文件（Ad-Hoc 标识 `test-5555...`），经硬编码 Google Drive 下载链接动态解码真实 C2 并借助 LaunchAgents 持久潜伏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac` |
| 归档包 SHA-256 / 体积 | `34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da` / `98,977` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **SysJoker** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门]] |
| 归档内核心路径 | `SysJoker/types-config.ts` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=test-555549448174817ef4cf398d975b7860466eaec7`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [SysJoker.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/SysJoker.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SysJoker.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **前端源码扩展名伪装可执行体**：二进制文件以 `.ts`（TypeScript 源码）命名却实为 Universal Fat Mach-O（Ad-Hoc 临时签名 `test-555549448174817ef4cf398d975b7860466eaec7`），链接 `libc++` 与 `libcurl.4.dylib`，极具开发者环境迷惑性。
- **Google Drive 死信箱动态寻址**：静态直接提取出硬编码死信箱地址 `hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`，通过合法云盘文档动态下发编码 C2 域名，并配合 `launchd_persist` 长期驻留。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 文件扩展名为 `.ts` 但文件头为 Mach-O Universal Fat + 硬编码 Google Drive 下载型死信箱 + LaunchAgents 驻留 | **直接命中** |
| `HSDR` | 拦截伪装源码文件被直接执行后访问 Google Drive 死信箱并写入持久化配置 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_developer_supply_chain_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`typescript_source_file_extension_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`ts_extension_macho_camouflage`, `universal_fat_adhoc_test_id`, `google_drive_dead_drop_c2`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
