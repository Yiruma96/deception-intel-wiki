---
title: "[sample] APT_OceanLotus_FlashUpdate_05e5ba08（APT32伪装FlashUpdate.app劫持com.apple.Application+隐藏Dock+清除隔离）"
category: APT攻击
platform: macOS
family: OceanLotus
sha256: 05e5ba08be06f2d0e2da294de4c559ca33c4c28534919e5f2f6fc51aed4956e3
archive_sha256: e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4
first_seen: Historical/LocalPool
parent_event: "[[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OceanLotus.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OceanLotus.zip"
attack_surface: ["macos_fake_flash_updater_app", "macos_apt_implant"]
coercion_mechanisms: ["fake_adobe_flash_update_lure"]
evasion_techniques: ["spoofed_com_apple_bundle_id", "lsui_element_dock_hiding", "quarantine_bypass", "universal_fat_stage2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OceanLotus]
created: 2026-12-06
updated: 2026-12-06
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
| 本地实体归档路径（密码 `infect3d / infected`） | [OceanLotus.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OceanLotus.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OceanLotus.zip`) |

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
