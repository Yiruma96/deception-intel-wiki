---
title: "[sample] APT_NukeSped_CoinbaseCareers_fe336a03（朝鲜Lazarus假Coinbase高薪招聘PDF伪装Universal Fat后门）"
category: APT攻击
platform: macOS
family: NukeSped
sha256: fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853
archive_sha256: c00c36b90ab81e1f992991aa89125ea38500a013bc11b420e810a173ab9fcb2f
first_seen: Historical/LocalPool
parent_event: "[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\NukeSped.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\NukeSped.zip"
attack_surface: ["macos_trojanized_job_offer_binary", "macos_apt_implant"]
coercion_mechanisms: ["fake_coinbase_career_pdf_lure", "social_engineering_gatekeeper_bypass"]
evasion_techniques: ["pdf_underscore_filename_spoof", "universal_fat_binary", "embedded_decoy_pdf_header", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, NukeSped]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_NukeSped_CoinbaseCareers_fe336a03（朝鲜Lazarus假Coinbase高薪招聘PDF伪装Universal Fat后门）

> **一句话核心结论**：真实 Objective-See `NukeSped.zip` 实测样本（`Coinbase_online_careers_2022_07.pdf_`，`fe336a032b56`），朝鲜 Lazarus 延续 Operation Dream Job 经典路线，以假 Coinbase 招聘职位描述 `.pdf_` 伪装 Universal Fat 可执行后门，内嵌真实 PDF 元数据掩护并建立持久化控制。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853` |
| 归档包 SHA-256 / 体积 | `c00c36b90ab81e1f992991aa89125ea38500a013bc11b420e810a173ab9fcb2f` / `81,185,882` 字节（含 `7` 项） |
| 威胁家族 / 平台 / 来源池 | **NukeSped** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]] |
| 归档内核心路径 | `NukeSped/N/Coinbase_online_careers_2022_07.pdf_` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `dns_or_proxy_hijack, launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [NukeSped.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/NukeSped.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\NukeSped.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **招聘文档双扩展名/尾划线伪装**：可执行二进制命名为 `Coinbase_online_careers_2022_07.pdf_`（Universal Fat 双架构 Mach-O），并内嵌真实 Adobe PDF 元数据（`ns.adobe.com/pdf/1.3/`、`xap/1.0/`）用于在执行同时打开诱饵招聘简章。
- **持久化与网络探测**：链接 `libcurl.4.dylib`，静态命中 `launchd_persist` 与 `dns_or_proxy_hijack`，用于针对加密行业高薪求职者的精准远控植入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 文件名以 `.pdf_` 结尾的未签名 Universal Fat Mach-O 可执行文件 + 内嵌 PDF 头 + LaunchAgents 驻留 | **直接命中** |
| `HSDR` | 拦截伪装文档的可执行体启动后释放真实 PDF 同时外联 C2 与写入持久化项 | **直接命中** |
| `3B-Agent` | 识别招聘场景下诱导手动绕过 Gatekeeper 打开伪 PDF 职位说明的高危社工链 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_job_offer_binary`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_coinbase_career_pdf_lure`, `social_engineering_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`pdf_underscore_filename_spoof`, `universal_fat_binary`, `embedded_decoy_pdf_header`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
