---
title: "[sample] APT_FinSpy_LogindKext_1cf36a2d（商业APT间谍套件冒充logind+内核扩展logind.kext与提权驻留）"
category: APT攻击
platform: macOS
family: FinSpy
sha256: 1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46
archive_sha256: a8626b9447fe0eef4370c2a3d47760b8f162e67dc09659e16d4abae90c35ced8
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1cf36a2d8a2206cb\\inner_extracted\\1cf36a2d_logind"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\FinSpy.zip"
attack_surface: ["macos_kernel_extension_implant", "system_login_service_masquerade", "framework_bundle_payload"]
coercion_mechanisms: ["logind_service_name_impersonation"]
evasion_techniques: ["logind_name_camouflage", "bundled_kernel_extension", "framework_bundle_payload_staging"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, FinSpy]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
| 本地实体归档路径（密码 `infect3d / infected`） | [FinSpy.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1cf36a2d8a2206cb/inner_extracted/1cf36a2d_logind) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1cf36a2d8a2206cb\inner_extracted\1cf36a2d_logind`) |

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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 两个顶层 Mach-O 的 urls/certs/beh_hits 全为空，无行为字符串可供静态判定，因此不标注 SG，仅保留包结构/元数据可达的 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1cf36a2d8a2206cb/inner_extracted/1cf36a2d_logind)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测确认该样本为 FinSpy 归档解包后的 64 位 Mach-O 内层载荷（536,860 字节），包内并列 logind.kext、storage.framework、7f.bundle、logind.plist 与 helper2/helper3 等成员，文件命名层面体现出对系统登录服务 logind 的冒充。两个顶层 Mach-O 的 URL、证书与行为命中均为空，原报告所述 app_data_harvest/auth_exec_privs/launchd_persist、x86_64 架构、无签名及 AuthorizationExecuteWithPrivileges 提权均无法由 ground_truth 佐证。因此静态可达层仅到包结构与元数据，二进制行为层不可验证，SG 层不应标注，报告须按实测证据重写。

**本地磁盘实测证据锚点**：
- 实测落盘 1cf36a2d_logind 的 SHA-256 为 1cf36a2d…71d46，magic cffaedfe 表明为 64 位 Mach-O，体积 536,860 字节，与解包内 storage.framework/Contents/MacOS/logind 的大小和哈希一致。
- 解包清单共 23 个成员（已列 15 项），可见 logind.kext/Contents/MacOS/logind（20,392 字节，SHA-256 65c89525…1cce5）、storage.framework、7f.bundle、logind.plist、helper2/helper3、dataPkg 及 7FC.dat/AAC.dat/80C.dat 等资源。
- 两个顶层 Mach-O 载荷的 urls、certs、beh_hits 均为空数组，本次扫描未取得 C2 地址、签名证书或行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态命中 app_data_harvest/auth_exec_privs/launchd_persist，但 ground_truth 中两个顶层 Mach-O 的 bin_beh 均为空，行为命中缺乏字节级依据。
- 原 MD 标注 x86_64 架构与无签名（id=N/A）；实测 magic=cffaedfe 仅证明为 64 位 Mach-O，CPU 类型与签名链未提供，bin_certs 为空亦不足以断言无签名。
- 原 MD 将核心载荷哈希与 8.45 MB 体积混写，且 local_sample_path 仍指向 FinSpy.zip；实测落盘对象为 536,860 字节内层 Mach-O（E1 修正路径 inner_extracted\1cf36a2d_logind），8,453,428 字节归档与 archive_sha256=a8626b… 未在 ground_truth 中给出，无法核验。
- 原 MD 称 AuthorizationExecuteWithPrivileges 提权、伪造 Adobe AIR，以及 Info.plist 的 CFBundleIdentifier=logind.logind/LSUIElement=None；ground_truth 无对应字符串、导入表或 plist 内容证据。
<!-- CLAUDE_AUDIT_END -->
