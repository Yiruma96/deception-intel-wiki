---
title: "[sample] APT_FinSpy_LogindKext_1cf36a2d（商业APT间谍套件冒充logind+内核扩展logind.kext与提权驻留）"
category: APT攻击
platform: macOS
family: FinSpy
sha256: 1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46
archive_sha256: a8626b9447fe0eef4370c2a3d47760b8f162e67dc09659e16d4abae90c35ced8
first_seen: Historical/LocalPool
parent_event: "[[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FinSpy.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FinSpy.zip"
attack_surface: ["macos_apt_implant", "macos_kernel_extension_abuse", "macos_admin_elevation"]
coercion_mechanisms: ["fake_adobe_air_or_system_login_service_camouflage"]
evasion_techniques: ["system_logind_name_impersonation", "kernel_extension_logind_kext", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, FinSpy]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_FinSpy_LogindKext_1cf36a2d（商业APT间谍套件冒充logind+内核扩展logind.kext与提权驻留）

> **一句话核心结论**：真实 Objective-See `FinSpy.zip` 实测 macOS 商业间谍套件（`1cf36a2d8a22`，8.45 MB），以 `org.logind.ctp.archive` 打包伪装系统登录服务 `logind`，附带内核扩展 `logind.kext` 与 `logind.plist`，借 `AuthorizationExecuteWithPrivileges` 提权后实施系统级隐蔽监控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46` |
| 归档包 SHA-256 / 体积 | `a8626b9447fe0eef4370c2a3d47760b8f162e67dc09659e16d4abae90c35ced8` / `8,453,428` 字节（含 `23` 项） |
| 威胁家族 / 平台 / 来源池 | **FinSpy** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]] |
| 归档内核心路径 | `FinSpy/org.logind.ctp.archive/storage.framework/Contents/MacOS/logind` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=logind.logind` / `LSUIElement=None` |
| 静态命中行为特征 | `app_data_harvest, auth_exec_privs, launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [FinSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FinSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FinSpy.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **伪装系统登录守护进程与内核扩展**：归档包含 `storage.framework/Contents/MacOS/logind`、`logind.kext`（`CFBundleIdentifier=logind.logind`）及 `logind.plist` 持久化配置，深度模仿 macOS 原生认证基础设施。
- **提权与全机采集能力**：静态检出 `auth_exec_privs`、`launchd_persist` 与 `app_data_harvest`，用于长期截取通讯、语音与本地文档。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名/非苹果签发 `logind` 框架捆绑 `logind.kext` 内核扩展与 `LaunchDaemons/Agents` 配置 | **直接命中** |
| `HSDR` | 强拦截非常规进程请求管理员提权加载未公证内核扩展与注册系统持久化 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_kernel_extension_abuse`, `macos_admin_elevation`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_adobe_air_or_system_login_service_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`system_logind_name_impersonation`, `kernel_extension_logind_kext`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
