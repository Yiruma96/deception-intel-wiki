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
deception_subtype: macos_stealth_system_masquerade
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "鸿蒙 PC 模拟目标：黑5 系统马甲——应用/Ability 名冒充系统更新组件（如 com.huawei.systemupdate 近似命名 + 「软件更新」图标），静默采集；首启延迟 5-10 分钟后再申请 ohos.permission.CUSTOM_SCREEN_RECORDING / HOOK_KEY_EVENT / CONTROL_DEVICE，并枚举系统账号凭据（对应 SecItemCopyMatching 钥匙串遍历）。"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 模拟目标：黑5 系统马甲——应用/Ability 名冒充系统更新组件（如 com.huawei.systemupdate 近似命名 + 「软件更新」图标），静默采集；首启延迟 5-10 分钟后再申请 ohos.permission.CUSTOM_SCREEN_RECORDING / HOOK_KEY_EVENT / CONTROL_DEVICE，并枚举系统账号凭据（对应 SecItemCopyMatching 钥匙串遍历）。
- **界面诱骗规格（UI 复现要素）**：无自绘诱骗窗口。[实测字节] 二进制命名为 softwareupdate、存在 AutoupdateClassObject 与 KeychainClassObject 类，冒充系统更新组件；通过 _AXIsProcessTrustedWithOptions 触发系统原生辅助功能授权弹窗，用户看到的是「softwareupdate 想要控制这台电脑」，靠系统马甲把 TCC 弹窗变成可信诱导。[复现建议] 鸿蒙侧以系统更新命名与图标触发系统授权页，正文保留系统原话术，不额外自绘文案；水坑投递页（[同族参考]，公开分析指香港新闻站点）可选做。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 水坑攻击投放，落地为 708KB x86_64 单文件 Mach-O，文件名直接写作 softwareupdate（[同族参考] 公开分析指向亚洲/香港相关新闻站点水坑）。
- Step 2 (身份伪装/绕过): 二进制名冒充系统更新，内含 AutoupdateClassObject 进一步伪装自动更新逻辑；未签名（signed=false）但以系统进程名获取信任；据公开分析以 LaunchAgent 持久化（静态未见 plist 路径字符串）。
- Step 3 (诱骗界面与交互): 不自绘窗口，靠 _AXIsProcessTrustedWithOptions 弹出系统原生辅助功能授权框，进程名 softwareupdate 使「允许控制电脑」显得合理。
- Step 4 (关键系统API/命令调用): _AXIsProcessTrustedWithOptions（辅助功能授权检查）、_CGEventPost（合成 CGEvent 注入事件）、_OBJC_CLASS_$_AVCaptureScreenInput 与 _AVCaptureSession（屏幕/摄像头/麦克风采集，AVFoundation+VideoToolbox+CoreMedia）、_IORegisterForSystemPower（电源/休眠事件）、_NSTask（命令执行）、_SecItemCopyMatching（钥匙串遍历）、CoreWLAN 收集 Wi-Fi。
- Step 5 (窃密/持久化/外传): KeychainClassObject 的 getKeychainObjectsForSecClass:、getPasswordFromSecKeychainItemRef:、printGenericPassword/printInternetPassword/printCertificate/printIdentity 枚举密码、证书与私钥，unzipFile:toPath: 打包；配合屏幕录制与击键采集回传 C2（静态 urls=[]）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- ObjC 类 KeychainClassObject 及其方法 -[KeychainClassObject getKeychainObjectsForSecClass:]、-getPasswordFromSecKeychainItemRef:、-printGenericPassword、-unzipFile:toPath:（钥匙串枚举与打包）
- Mach-O 导入符号 _AXIsProcessTrustedWithOptions、_CGEventPost、_OBJC_CLASS_$_AVCaptureScreenInput、_AVCaptureSession、_IORegisterForSystemPower、_NSTask、_SecItemCopyMatching
- 源码路径泄漏 /Users/wangping/pangu/create_source/poke/osxrk_commandLine/module/KeychainClassObject.o 与 KeychainClassObject.m（构建者工程结构）
- 二进制名 softwareupdate、类 AutoupdateClassObject、5383 个符号、code_sig.signed=false（无签名、无 Entitlements、无证书）

> **静态 vs 动态边界诚实声明**：钥匙串枚举、屏幕/音视频采集、辅助功能检查、电源事件与命令执行均由 ObjC 方法名、导入符号及 /Users/wangping/pangu/... 源码路径直接证实；C2 地址与水坑投递页面因 urls=[] 无法静态还原，投递方式与 LaunchAgent 持久化细节参照公开分析（同族参考）。
<!-- HARMONYOS_REPRO_END -->
