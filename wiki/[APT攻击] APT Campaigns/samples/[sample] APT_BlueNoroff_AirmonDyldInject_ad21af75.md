---
title: "[sample] APT_BlueNoroff_AirmonDyldInject_ad21af75（朝鲜BlueNoroff 20MB全栈套件：InjectWithDyld+根证书+辅助功能+截屏+osascript七维全中）"
category: APT攻击
platform: macOS
family: BlueNoroff
sha256: ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff
archive_sha256: e51c5a004709042669970d8bfe77025d6e14ae4189ec647a3338d8009a3503ab
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BlueNoroff.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BlueNoroff.zip"
attack_surface: ["macos_apt_implant", "macos_root_ca_install", "macos_tcc_a11y_abuse", "macos_screen_capture"]
coercion_mechanisms: ["dprk_crypto_vc_targeted_delivery"]
evasion_techniques: ["universal_fat_dyld_injection_loader", "adhoc_injectwithdyld_id", "root_ca_and_proxy_mitm"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, BlueNoroff]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_BlueNoroff_AirmonDyldInject_ad21af75（朝鲜BlueNoroff 20MB全栈套件：InjectWithDyld+根证书+辅助功能+截屏+osascript七维全中）

> **一句话核心结论**：真实 Objective-See `BlueNoroff.zip` 实测 20.3 MB 综合攻击套件（核心 Universal Fat `airmond` `ad21af758af2`，Ad-Hoc `InjectWithDyldAmd64-5555...`），一次性命中 **7 项高危能力**（辅助功能 API、流氓根证书注入、截屏/击键、`osascript`、浏览器/钱包窃密、代理劫持与远程拉取）。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff` |
| 归档包 SHA-256 / 体积 | `e51c5a004709042669970d8bfe77025d6e14ae4189ec647a3338d8009a3503ab` / `20,348,655` 字节（含 `12` 项） |
| 威胁家族 / 平台 / 来源池 | **BlueNoroff** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]] |
| 归档内核心路径 | `BlueNoroff/airmond-ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=InjectWithDyldAmd64-555549447f98eb9aab473e57973f4748108c78d4`) |
| 静态命中行为特征 | `a11y_ax_api, browser_or_wallet_theft, dns_or_proxy_hijack, osascript, remote_stage_fetch, root_cert_install, screen_or_key_capture` |
| 本地实体归档路径（密码 `infect3d`） | [BlueNoroff.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BlueNoroff.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BlueNoroff.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **国家级 APT 全栈 macOS 工具箱实证**：单归档即集成 `InjectWithDyldAmd64` 注入器与 Go/C++ 远控模块，全面覆盖 `a11y_ax_api`、`root_cert_install`、`screen_or_key_capture`、`osascript`、`browser_or_wallet_theft`、`dns_or_proxy_hijack` 与 `remote_stage_fetch`，凸显端侧必须同时防护界面诱骗与底层证书/TCC/DYLD 注入面。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_root_ca_install`, `macos_tcc_a11y_abuse`, `macos_screen_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dprk_crypto_vc_targeted_delivery`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_dyld_injection_loader`, `adhoc_injectwithdyld_id`, `root_ca_and_proxy_mitm`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
