---
title: "[sample] APT_KandyKorn_HLoader_3ea2ead8（朝鲜Lazarus假量化套利Bot投递Universal Fat HLoader与macOS RAT）"
category: APT攻击
platform: macOS
family: KandyKorn
sha256: 3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940
archive_sha256: 4694e335944522b257446394bef41c57b5af171aeb22d1efe6e4328b03a85946
first_seen: Historical/LocalPool
parent_event: "[[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KandyKorn.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KandyKorn.zip"
attack_surface: ["macos_apt_implant", "macos_developer_supply_chain_lure"]
coercion_mechanisms: ["discord_fake_crypto_arbitrage_bot_lure"]
evasion_techniques: ["universal_fat_swift_loader", "adhoc_hloader_codesign", "multi_stage_memory_reflective_rat"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, KandyKorn]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_KandyKorn_HLoader_3ea2ead8（朝鲜Lazarus假量化套利Bot投递Universal Fat HLoader与macOS RAT）

> **一句话核心结论**：真实 Objective-See `KandyKorn.zip` 实测样本（`KandyKorn/log` `3ea2ead8f3ce` + Universal Fat `HLoader-5555...`），朝鲜 Lazarus 借 Discord 冒充加密货币套利工具定向渗透区块链工程师，以 Swift 加载器 `HLoader` 隐蔽加载常驻内存的 macOS 远控模块。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940` |
| 归档包 SHA-256 / 体积 | `4694e335944522b257446394bef41c57b5af171aeb22d1efe6e4328b03a85946` / `4,409,186` 字节（含 `5` 项） |
| 威胁家族 / 平台 / 来源池 | **KandyKorn** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]] |
| 归档内核心路径 | `KandyKorn/log` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=HLoader-5555494485b460f1e2343dffaef9b94d01136320`) |
| 静态命中行为特征 | `app_data_harvest` |
| 本地实体归档路径（密码 `infect3d / infected`） | [KandyKorn.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/KandyKorn.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\KandyKorn.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Swift 通用双架构加载器实证**：归档内含 Ad-Hoc 临时签名 Universal Fat 加载器（CodeDirectory `HLoader-5555494485b460f1e2343dffaef9b94d01136320`，动态链接 `/usr/lib/swift`、`libobjc.A.dylib` 与 `Foundation`）及核心 `KandyKorn/log` x86_64 植入体（4.4 MB 归档）。
- **定向区块链人员数据收割**：命中 `app_data_harvest`，针对 macOS 工程师的加密钱包、私钥文件与浏览器/通讯数据实施定向回传与远程终端接管。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc `HLoader-5555...` 特征与 Lazarus KandyKorn 多阶段结构 | **直接命中** |
| `HSDR` | 捕获非公证开发脚本/Swift 加载器在运行期拉起内存隐蔽 RAT 与敏感目录遍历 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_developer_supply_chain_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`discord_fake_crypto_arbitrage_bot_lure`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_swift_loader`, `adhoc_hloader_codesign`, `multi_stage_memory_reflective_rat`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
