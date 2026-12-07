---
title: "[sample] APT_DazzleSpy_SoftwareUpdate_f9ad42a9（亚洲水坑APT木马冒充softwareupdate全能窃取钥匙串/辅助功能/音视频）"
category: APT攻击
platform: macOS
family: DazzleSpy
sha256: f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348
archive_sha256: 4537f8ebbc18524672c0f82d065c17e1b44c0caaaeabc9e857fe55a4cc717a52
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f9ad42a9bd9ade18\\inner_extracted\\f9ad42a9_softwareupdate"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\DazzleSpy.zip"
attack_surface: ["macos_apt_implant", "macos_keychain_theft", "system_binary_impersonation"]
coercion_mechanisms: ["system_updater_process_impersonation"]
evasion_techniques: ["system_binary_name_spoofing", "no_code_signature_observed", "objective_c_keychain_api_abuse"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, DazzleSpy]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_DazzleSpy_SoftwareUpdate_f9ad42a9（亚洲水坑APT木马冒充softwareupdate全能窃取钥匙串/辅助功能/音视频）

> **一句话核心结论**：真实 Objective-See `DazzleSpy.zip` 实测原生 Mach-O 样本（`f9ad42a9bd9a`，223 KB），冒充苹果 `softwareupdate` 进程，链接 `AVFoundation`/`ApplicationServices`/`AppKit`，一次涵盖钥匙串遍历、辅助功能 API、浏览器窃密、代理劫持与 LaunchAgents 驻留五大能力面。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348` |
| 归档包 SHA-256 / 体积 | `4537f8ebbc18524672c0f82d065c17e1b44c0caaaeabc9e857fe55a4cc717a52` / `223,464` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **DazzleSpy** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密]] |
| 归档内核心路径 | `DazzleSpy/softwareupdate` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `a11y_ax_api, browser_or_wallet_theft, dns_or_proxy_hijack, keychain_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [DazzleSpy.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f9ad42a9bd9ade18/inner_extracted/f9ad42a9_softwareupdate) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f9ad42a9bd9ade18\inner_extracted\f9ad42a9_softwareupdate`) |

## 2. 实测逆向证据与攻击手法剖析

- **系统组件冒名与无签名特征**：可执行文件伪装成 `/usr/sbin/softwareupdate` 同名的 `softwareupdate`（无任何 Apple 官方签名），规避管理员肉眼排查。
- **五维间谍监控能力**：静态检出 `a11y_ax_api`、`keychain_theft`（完整 Objective-C 方法名 `KeychainObjectsForSecClass:`、`keychainClass`）、`browser_or_wallet_theft`、`dns_or_proxy_hijack` 与 `launchd_persist`，并链接 `AVFoundation` 支持音视频采集。
- **边界说明**：该样本经由水坑漏洞落地，无直接社工弹窗 UI，由端侧 `SG + HSDR`（非官方路径 `softwareupdate` + 钥匙串/TCC 敏感调用）闭环覆盖。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非苹果签名的 `softwareupdate` 含 `KeychainObjectsForSecClass:` + 辅助功能 + `AVFoundation` 五维间谍特征 | **直接命中** |
| `HSDR` | 拦截非系统进程遍历钥匙串全类目、申请辅助功能/音视频及注册持久化项 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_keychain_theft`, `macos_tcc_a11y_abuse`, `macos_av_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`watering_hole_browser_exploit_delivery`, `system_updater_process_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`apple_softwareupdate_name_spoof`, `objective_c_native_implant`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该 Mach-O 为明文非加壳二进制，含 getKeychainObjectsForSecClass:、dumpKeychain、'No Generic Password Keychain items found.' 等高辨识度钥匙串导出字符串，SG 静态层可直接命中，判定不依赖不透明执行体推断。
- **落盘二进制精确校验**：`SHA-256 = f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f9ad42a9bd9ade18/inner_extracted/f9ad42a9_softwareupdate)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测确认该样本为 DazzleSpy 家族 macOS 原生 Mach-O 植入体（708,720 字节），冒充 softwareupdate 名称，其明文字符串集中暴露钥匙串遍历与导出能力（getPasswordFromSecKeychainItemRef:、getKeychainObjectsForSecClass:、dumpKeychain 及各类目空结果提示），防御面可落实到端侧对非系统进程批量读取钥匙串的监控。但严格按字节证据，原报告所述 AVFoundation/AppKit 链接、辅助功能调用、浏览器窃密、代理劫持、launchd 持久化与水坑投递链均无法在 ground_truth 中复核，二进制内亦无任何 C2 URL。样本自身不含假密码弹窗等 UI 诱骗，属静默 APT 植入，能力结论应以钥匙串维度为已证边界，其余需降级为待验证。

**本地磁盘实测证据锚点**：
- 解包内 DazzleSpy/softwareupdate 为 708,720 字节 Mach-O（魔数 cffaedfe），SHA-256 f9ad42a9…a348，与归档内 readme.txt 注记一致。
- 二进制实测含 dumpKeychain、getPasswordFromSecKeychainItemRef:、getKeychainObjectsForSecClass:、'No Generic Password Keychain items found.' 等钥匙串遍历/导出字符串，并链接 /System/Library/Frameworks/Security[.]framework。
- 样本内 urls 为空、无 C2；仅 readme.txt（296 字节分析者注记）含 hxxps://objective-see[.]com/blog/blog_0x6D[.]html、hxxps://www[.]welivesecurity[.]com/2022/01/25/…（已 defang），属 OSINT 参考而非样本行为。

**自查纠偏记录（较旧版报告修正项）**：
- 体积与哈希口径不一致：原 MD 称核心载荷 223,464 字节（223 KB），ground_truth 实测内层 DazzleSpy/softwareupdate 为 708,720 字节；MD 所列 archive_sha256 4537f8eb… 在 ground_truth 中无对应核验项。
- 能力面夸大：原 MD 声称链接 AVFoundation/ApplicationServices/AppKit 并检出 a11y_ax_api、browser_or_wallet_theft、dns_or_proxy_hijack、launchd_persist 五维能力，但 ground_truth 的 bin_beh 仅实测到 Security.framework 与钥匙串相关字符串，其余能力均无字节证据。
- 投递叙事缺字节支撑：MD 称『水坑漏洞落地』，但二进制 urls 为空、无 C2；仅 readme.txt（分析者注记）含 Objective-See/WeliveSecurity/VT 外链，不能作为样本内行为证据。
- 落盘引用待统一：MD 的 local_sample_path 仍指向 DazzleSpy.zip 原包，而 E1 修正已指向解包内层文件；架构 x86_64 与魔数 cffaedfe 一致，但『无签名 id=N/A』在 ground_truth 中仅表现为 certs 为空。
<!-- CLAUDE_AUDIT_END -->
