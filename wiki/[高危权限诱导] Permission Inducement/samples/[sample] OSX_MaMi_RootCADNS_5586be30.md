---
title: "[sample] OSX_MaMi_RootCADNS_5586be30（向System.keychain注入流氓根证书并劫持系统偏好设置DNS与截屏）"
category: 高危权限诱导
platform: macOS
family: OSX.MaMi
sha256: 5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571
archive_sha256: be8bf9b7942006513579b0df1c619ca18d70f7379d4f50fb9ebd7ea306877e15
first_seen: Historical/LocalPool
parent_event: "[[[事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MaMi.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MaMi.zip"
attack_surface: ["macos_root_ca_install", "macos_dns_hijack", "macos_screen_capture"]
coercion_mechanisms: ["fake_system_preferences_automation", "admin_elevation_for_network_config"]
evasion_techniques: ["quarantine_bypass", "system_keychain_root_ca_injection", "dns_server_tampering"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.MaMi]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_MaMi_RootCADNS_5586be30（向System.keychain注入流氓根证书并劫持系统偏好设置DNS与截屏）

> **一句话核心结论**：真实 Objective-See `MaMi.zip` 实测二进制（`5586be30d505`，191 KB），无签名 Mach-O 链接 `CoreGraphics`/`ApplicationServices`，通过操控 `System Preferences`、清除隔离属性向 `Keychains/System.keychain` 注入伪造根证书并篡改系统 DNS 实施全局中间人劫持与截屏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571` |
| 归档包 SHA-256 / 体积 | `be8bf9b7942006513579b0df1c619ca18d70f7379d4f50fb9ebd7ea306877e15` / `191,867` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.MaMi** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案]] |
| 归档内核心路径 | `MaMi/MaMi` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, dns_or_proxy_hijack, quarantine_bypass, screen_or_key_capture` |
| 本地实体归档路径（密码 `infect3d / infected`） | [MaMi.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MaMi.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MaMi.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **根证书与 DNS 双重劫持链**：静态串直接检出 `Keychains/System.keychain`、多处 `"System Preferences"` 窗口坐标与界面操控语句（`"System Preferences" to friendBounds`），以及 `dns_or_proxy_hijack`（修改系统网络 DNS 服务器指向攻击者解析节点）。
- **截屏与隔离绕过并行**：同时命中 `screen_or_key_capture`、`browser_or_wallet_theft` 与 `quarantine_bypass`，在完成流量劫持后持续回传桌面截图与会话凭据。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 Mach-O 同时操作 `System.keychain`、`System Preferences` 界面边界、DNS 篡改与截屏 API | **直接命中** |
| `HSDR` | 强拦截未签名进程写入系统根证书存储、篡改全局 DNS 与捕获屏幕图像 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_root_ca_install`, `macos_dns_hijack`, `macos_screen_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_system_preferences_automation`, `admin_elevation_for_network_config`
- **对抗规避手法（`evasion_techniques`）**：`quarantine_bypass`, `system_keychain_root_ca_injection`, `dns_server_tampering`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
