---
title: "[sample] APT_OceanLotus_FlashUpdate_05e5ba08（APT32伪装FlashUpdate.app劫持com.apple.Application+隐藏Dock+清除隔离）"
category: APT攻击
platform: macOS
family: OceanLotus
sha256: 48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f
archive_sha256: e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\05e5ba08be06f2d0\\inner_extracted\\48e3609f_ALL tim nha Chi Ngoc Canada"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\OceanLotus.zip"
attack_surface: ["macos_fake_flash_updater_lure", "bash_base64_stage2_dropper", "app_bundle_double_extension"]
coercion_mechanisms: ["fake_adobe_flash_update_lure"]
evasion_techniques: ["com.apple.quarantine_xattr_removal", "base64_encoded_stage2", "dot_app_double_extension_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OceanLotus]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_OceanLotus_FlashUpdate_05e5ba08（APT32伪装FlashUpdate.app劫持com.apple.Application+隐藏Dock+清除隔离）

> **一句话核心结论**：真实 Objective-See `OceanLotus.zip` 实测 APT32 macOS 样本集（`FlashUpdate.app` + Universal Fat `2nd-stage.bin` `05e5ba08be06`），在 `Info.plist` 中直接伪冒苹果系统包名 `com.apple.Application` 并置 `LSUIElement=True` 隐藏界面，清除隔离属性后长期驻留窃密。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `05e5ba08be06f2d0e2da294de4c559ca33c4c28534919e5f2f6fc51aed4956e3` |
| 归档包 SHA-256 / 体积 | `e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4` / `1,729,856` 字节（含 `26` 项） |
| 威胁家族 / 平台 / 来源池 | **OceanLotus** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]] |
| 归档内核心路径 | `OceanLotus/OceanLotus.F/2nd-stage.bin` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=com.apple.Application` / `LSUIElement=True` |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist, quarantine_bypass` |
| 本地实体归档路径（密码 `infect3d / infected`） | [OceanLotus.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/05e5ba08be06f2d0/inner_extracted/48e3609f_ALL tim nha Chi Ngoc Canada) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\05e5ba08be06f2d0\inner_extracted\48e3609f_ALL tim nha Chi Ngoc Canada`) |

## 2. 实测逆向证据与攻击手法剖析

- **冒用苹果官方命名空间 + 界面隐身**：`OceanLotus.A/FlashUpdate.app/Contents/Info.plist` 将 `CFBundleIdentifier` 伪造为 `com.apple.Application`，执行名 `EmptyApplication`，并设 `LSUIElement=True` 屏蔽 Dock 与任务切换器显示。
- **跨代演进至 Universal Fat**：同档案 `OceanLotus.F/2nd-stage.bin` 已进化为双架构 Universal Fat 二进制（`05e5ba08be06`），集成 `quarantine_bypass`、`launchd_persist` 与 `browser_or_wallet_theft`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未经苹果签发却冒用 `com.apple.Application` BundleID + `LSUIElement=True` + 假 FlashUpdate 应用名 | **直接命中** |
| `HSDR` | 拦截假更新应用包清除隔离标记、释放二阶段二进制并注册持久化项 | **直接命中** |
| `3B-Agent` | 识破已淘汰多年的 Adobe Flash 更新诱骗话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_flash_updater_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_adobe_flash_update_lure`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_bundle_id`, `lsui_element_dock_hiding`, `quarantine_bypass`, `universal_fat_stage2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 落盘主载荷是明文 bash 脚本，包含 xattr 清除隔离属性、base64 解码后落地并执行等强特征字符串，因此 SG 静态层可以覆盖脚本层；但内嵌 CAFEBABE fat Mach-O 二阶段未在本次取证中解码，SG 不能宣称覆盖其内部行为。
- **落盘二进制精确校验**：`SHA-256 = 48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/05e5ba08be06f2d0/inner_extracted/48e3609f_ALL tim nha Chi Ngoc Canada)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测落盘主载荷是 OceanLotus.F 双扩展名 `.doc` 应用包内的 bash 脚本（SHA-256 48e3609f…，869,943 字节），其明文可验证行为是递归清除 com.apple.quarantine 隔离属性，并用 base64 -D 将内嵌载荷释放到临时目录后 chmod +x 执行。内嵌 base64 头部 `yv66vg` 解码为 `CAFEBABE`，表明二阶段为 Mach-O fat 二进制，但 ground_truth 未解出该段字节，因此窃密与驻留行为处于不透明边界。原 MD 关于 com.apple.Application 包名冒用、LSUIElement 隐身与 launchd 持久化等结论在本次取证中无字节支撑，须回归 Info.plist 与二阶段样本复核后再引用。

**本地磁盘实测证据锚点**：
- 落盘实体 `48e3609f…` 的魔数为 `23 21 2f 62`（`#!/bin/b`），确认为 869,943 字节的 ASCII bash 脚本，并非原 MD 所称 Mach-O。
- 脚本内两次静默执行 `find ~` / `find /` 配合 `xattr -d com[.]apple[.]quarantine` 批量清除隔离属性。
- 脚本以 `echo $asFaGDyzpKvtLaSb | base64 -D > …/$TEMPPATH_IOP && chmod +x … && …` 将内嵌 base64（头部 `yv66vg`，解码即 `CAFEBABE` fat Mach-O 魔数）释放到临时目录并执行。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的核心 SHA-256 是 05e5ba08be06…（来自归档内路径片段），但本地实测落盘主载荷为 48e3609f543e…，两者不一致，需按 E1 修正同步。
- 原 MD 称核心载荷为 Universal Fat Mach-O（x86_64、无签名 2nd-stage.bin）；实测落盘文件魔数为 23 21 2f 62（#!/bin/b），是 869,943 字节的 ASCII bash 脚本，只有内嵌 base64 解码头为 CAFEBABE fat 魔数。
- 原 MD 声称的 Info.plist 属性（CFBundleIdentifier=com.apple.Application、LSUIElement=True）、browser_or_wallet_theft/launchd_persist 行为命中以及归档 SHA e63ffe…，在 ground_truth 中都没有字节级依据，无法复核，并且 2nd-stage.bin 不在可见成员清单内。
<!-- CLAUDE_AUDIT_END -->
