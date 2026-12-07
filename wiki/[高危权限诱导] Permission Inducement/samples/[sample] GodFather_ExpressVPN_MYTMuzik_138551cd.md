---
title: "[sample] GodFather_ExpressVPN_MYTMuzik_138551cd（双重包名劫持ExpressVPN+Viber无障碍类+OPPO白名单）"
category: 高危权限诱导
platform: Android
family: GodFather
sha256: 138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4
first_seen: 2023-02-01
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\138551cd96762283\\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, GodFather]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] GodFather_ExpressVPN_MYTMuzik_138551cd（双重包名劫持ExpressVPN+Viber无障碍类+OPPO白名单）

> **一句话核心结论**：GodFather 样本（6.10 MB，SDK 31）呈现罕见的“跨品牌三重拼贴伪装”：包名劫持 `com.expressvpn.vpn`、桌面冒充土耳其音乐应用 `MYT Müzik`、无障碍服务类名劫持 `com.viber.voip.InputService`，并内嵌 `OPPO_COMPONENT_SAFE` 厂商适配与 10 类控屏/录屏/锁屏侦测 API。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4` |
| 威胁家族 / 平台 | **GodFather** / Android |
| 捕获日期（MalwareBazaar） | `2023-02-01` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持]] |
| 包名 / 应用名 | `com.expressvpn.vpn` / `MYT Müzik` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=31` / 共 `22` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| 本地样本实体路径 | [138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/138551cd96762283/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\138551cd96762283\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk`) |
| 本地加密归档包（密码 `infected`） | [138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨品牌三重身份拼贴**：APK 包名直接盗用 `com.expressvpn.vpn`，桌面显示为土耳其热门音乐下载工具 `MYT Müzik`，而 Manifest 中注册的无障碍服务类名却伪装为即时通讯软件 Viber 的 `com.viber.voip.InputService`（证书为通用伪造 `CN=Android`）。
- **国产厂商定制权限与降级文案**：清单除无障碍、悬浮窗、通知监听与电池白名单外，显式申请 `OPPO_COMPONENT_SAFE` 权限以规避国产 ROM 后台查杀；字符串资源内置兜底提示 `"Could not find the default accessibility settings activity. Please configure..."` 应对定制系统设置页路径差异。
- **完整控屏窃密武器库**：DEX 明文检出 10 项高敏行为，涵盖 `a11y_dispatch_gesture`、`type_accessibility_overlay`（借无障碍层免悬浮窗权限遮屏）、`keyguard_pin_check`、`mediaprojection_capture`、`virtual_display` 与 `package_installer_session`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 包名（ExpressVPN）/应用名（MYT Müzik）/服务类（Viber）/签名证书四重身份严重冲突 + 10 项高敏 DEX API | **直接命中** |
| `HSDR` | 监测音乐类应用跳转无障碍设置页并申请 `TYPE_ACCESSIBILITY_OVERLAY` 与录屏权限 | **直接命中** |
| `3B-Agent` | 识别音乐播放器与无障碍+录屏+包安装能力的强语义矛盾 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_notification_listener`, `android_media_projection`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_music_app_lure`, `manual_settings_fallback_prompt`
- **对抗规避手法（`evasion_techniques`）**：`hijacked_expressvpn_package_name`, `hijacked_viber_accessibility_class`, `oppo_oem_safe_permission`, `type_accessibility_overlay_abuse`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,888,076 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/138551cd96762283/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,888,076 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,888,076 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES, READ_CONTACTS, SYSTEM_ALERT_WINDOW, createVirtualDisplay。
<!-- CLAUDE_AUDIT_END -->
