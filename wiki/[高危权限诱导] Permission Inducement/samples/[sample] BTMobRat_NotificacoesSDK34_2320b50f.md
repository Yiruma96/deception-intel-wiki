---
title: "[sample] BTMobRat_NotificacoesSDK34_2320b50f（SDK34 冒充系统Notificações+零亮度黑屏+虚拟屏+录屏全栈10API远控）"
category: 高危权限诱导
platform: Android
family: BTMobRat
sha256: 2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2320b50f40847173\\2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, BTMobRat]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BTMobRat_NotificacoesSDK34_2320b50f（SDK34 冒充系统Notificações+零亮度黑屏+虚拟屏+录屏全栈10API远控）

> **一句话核心结论**：SDK 34 葡语全栈远控 BTMobRat 样本（`com.infoworks.notificationhub`），桌面直接冒充系统 `Notificações`（通知中心），采用调试证书签名、申请 40 项权限，DEX 一次性明文命中零亮度黑屏、录屏、虚拟显示、手势派发与锁屏检测全部 10 项控屏 API。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127` |
| 威胁家族 / 平台 | **BTMobRat** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包]] |
| 包名 / 应用名 | `com.infoworks.notificationhub` / `Notificações` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=34` / 共 `40` 项 |
| 签名证书 | `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US` |
| DEX 敏感 API 命中 | `a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, keyguard_pin_check, mediaprojection_capture, screen_brightness_zero, virtual_display, webview_js_interface` |
| 本地样本实体路径 | [2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2320b50f40847173/2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2320b50f40847173\2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.apk`) |
| 本地加密归档包（密码 `infected`） | [2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **系统组件冒名与 Debug 签名**：以 `Notificações` 冒充系统通知中心，却由 `CN=Android Debug, O=US` 调试证书签发，注册随机名无障碍服务 `com.infoworks.notificationhub.xtvrfkprasrpqlibl`。
- **黑屏隐藏远控完整武器库**：DEX 明文检出 10 项高敏行为：`screen_brightness_zero`（将屏幕亮度调零遮蔽受害者视线）、`mediaprojection_capture`、`virtual_display`、`a11y_dispatch_gesture`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check` 与 `webview_js_interface`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Debug 证书冒充系统 `Notificações` + 40 权限 + 10 项黑屏/录屏/手势全栈 API | **直接命中** |
| `HSDR` | 监测非系统应用同时申请无障碍、录屏并将屏幕亮度压零执行后台手势操作 | **直接命中** |
| `3B-Agent` | 阻断假通知中心引导用户开启高危无障碍与录屏授权 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_media_projection`, `android_blackscreen_hvnc`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_system_notifications_hub_lure`
- **对抗规避手法（`evasion_techniques`）**：`screen_brightness_zero_stealth_hvnc`, `target_sdk_34_adaptation`, `android_debug_cert_abuse`, `virtual_display_hidden_ops`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（5 DEX, 4,382,864 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2320b50f40847173/2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（5 个 DEX 共 4,382,864 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 5 个未加壳 DEX（总计 4,382,864 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
