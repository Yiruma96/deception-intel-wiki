---
title: "[sample] APT_APT28_XAgent_2a854997（APT28 macOS间谍框架六维能力全开：TCC+辅助功能+截屏+Firefox密码SQL+仿苹果C2）"
category: APT攻击
platform: macOS
family: XAgent
sha256: 2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea
archive_sha256: 50c52228d058ae32a288180030c5ab7e0f676ef06095adb32f3674829d33cced
first_seen: Historical/LocalPool
parent_event: "[[[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Xagent.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Xagent.zip"
attack_surface: ["macos_apt_implant", "macos_tcc_a11y_abuse", "macos_browser_credential_theft", "macos_screen_capture"]
coercion_mechanisms: ["apt28_komplex_pdf_dropper_chain"]
evasion_techniques: ["apple_typosquat_c2_domains", "direct_sqlite_moz_logins_query", "tcc_database_probing"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, XAgent]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_APT28_XAgent_2a854997（APT28 macOS间谍框架六维能力全开：TCC+辅助功能+截屏+Firefox密码SQL+仿苹果C2）

> **一句话核心结论**：真实 Objective-See `Xagent.zip` 实测 APT28 macOS 间谍木马（`2a854997a44f`，116 KB），一次命中六大高危能力面：辅助功能 API、TCC 数据库探测、提权接口、截屏/击键监听、直查 `moz_logins` 窃取 Firefox 密码，并以 `apple-iclods[.]org` 等仿冒苹果域名隐蔽回传。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea` |
| 归档包 SHA-256 / 体积 | `50c52228d058ae32a288180030c5ab7e0f676ef06095adb32f3674829d33cced` / `116,784` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **XAgent** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控]] |
| 归档内核心路径 | `XAgent/XAgent` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `a11y_ax_api, app_data_harvest, auth_exec_privs, browser_or_wallet_theft, screen_or_key_capture, tcc_db_access` |
| 本地实体归档路径（密码 `infect3d / infected`） | [Xagent.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Xagent.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Xagent.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **六大监控能力实证**：无签名 x86_64 Mach-O 同时触发 `a11y_ax_api`、`tcc_db_access`、`auth_exec_privs`、`screen_or_key_capture`、`browser_or_wallet_theft` 与 `app_data_harvest`。
- **定向 Firefox 密码库 SQL 实证**：静态提取出完整增量抽取语句 `Password FROM moz_logins WHERE timePasswordChanged/1000 BETWEEN ? AND ?`，精准窃取指定时间窗内变更的网页登录口令。
- **仿冒苹果官方 C2 集群**：内置多组形似苹果基础设施的 C2 地址 `apple-iclods[.]org`、`apple-checker[.]org`、`apple-search[.]info` 及裸 IP `23[.]227[.]196[.]215`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 Mach-O 同时含 `moz_logins` 窃密 SQL、`TCC.db`、辅助功能 API 及 `apple-iclods[.]org` 仿冒域名 | **直接命中** |
| `HSDR` | 监测非浏览器进程查询 Firefox 密码库、探测 TCC 权限表并持续截屏外联仿冒域 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_tcc_a11y_abuse`, `macos_browser_credential_theft`, `macos_screen_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apt28_komplex_pdf_dropper_chain`
- **对抗规避手法（`evasion_techniques`）**：`apple_typosquat_c2_domains`, `direct_sqlite_moz_logins_query`, `tcc_database_probing`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
