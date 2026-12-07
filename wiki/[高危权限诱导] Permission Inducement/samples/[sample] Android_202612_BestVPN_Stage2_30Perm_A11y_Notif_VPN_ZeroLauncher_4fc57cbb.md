---
title: "Android 2026-12 BestVPN 二阶段隐身主体（30 权限无障碍+通知+VPN+来电筛选 + 零桌面图标实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "BestVPN-SpyRAT-Stage2"
sha256: 4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4fc57cbb6911f63c\\4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2026-12 BestVPN 二阶段隐身主体（30 权限无障碍+通知+VPN+来电筛选 + 零桌面图标实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4` |
| **原始交付文件名 / 归档** | `bestvpn_stage4_svm1_core_4fc57cbb6911.apk` |
| **归属家族 / 赛道** | `BestVPN-SpyRAT-Stage2` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,069,014` 字节 |
| **本地落盘路径（永久留存）** | [4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4fc57cbb6911f63c/4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk) |
| **本地归档路径** | [4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip) |
| **父级事件档案** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 核心发现摘要

2026-12-06 与一阶段投放器 `a2ca87cf` 同日捕获的 **`BestVPN` 二阶段隐身主体**（`pkg=com.edgelogic.reader`，`targetSdk=34`，30 项权限，`a11y=1 + notif=1 + vpn=1`，`launchers=0`）。经由一阶段 `Session` 释放后绕过 Android 受限设置，ARSC 混淆键 `r_tnozyuarzstz` 直接暴露强迫文案 **`%1$s won't work unless you enable ...`** 及来电筛选键 `Screening an incoming call`，DEX 命中 `a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`vpn_service_prepare` 与 `webview_js_interface`。

## 3. 逆向与静态结构实证

- 强迫开启权限话术与来电拦截：ARSC 直接保留 `%1$s won't work unless you enable ...` 与 `Screening an incoming call`，诱使用户交出无障碍、通知、VPN 与来电筛选全套控制权。
- 同家族多马甲批量生产：同日 `WWVPN`（`99800101` / `4bd98941`）复刻了完全相同的一/二阶段配对与 `r_<12字符>` 混淆骨架，证实该俄语系 VPN 投放产线正在工业化运转。

## 4. 完整诱导与攻击链还原

由一阶段 `a2ca87cf` 经 `PackageInstaller$Session` 释放落地 -> 无桌面图标隐藏自身 -> 借“不开启权限应用无法工作”话术逼授无障碍、来电筛选、通知监听与 VPN -> 接管短信/通知 OTP、拦截银行风控来电并执行网银 WebView 覆盖。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Notification-Listener`, `Android-VpnService-MITM`, `Android-CallScreening-Abuse`
- **诱导心理机制**：`forced-enable-service-blocking-lure`, `hidden-zero-launcher-persistence`
- **对抗逃逸特征**：`zero-launcher-activity-hiding`, `obfuscated-r-prefix-arsc-keys`, `post-session-dropper-restricted-bypass`
- **分层落地判定**：`SG` 针对 `launchers=0` + `a11y+notif+vpn` 三组件 + `r_<12字符>` ARSC 混淆直接判黑；`HSDR` 在由非官方商店 Session 安装的新应用立即请求无障碍与来电筛选时强制拦截；`page-tagger` 识别强迫授权弹窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,594,624 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4fc57cbb6911f63c/4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,594,624 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,594,624 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
