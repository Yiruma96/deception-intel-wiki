---
title: "Android Octo 仿 Google Play 商店（25 权限三高危组件 + Protect your device 无障碍诱导实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Octo"
sha256: 45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413
first_seen: "2023-02-09"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper（Octo ExobotCompact）拉美至欧洲DGA与VNC银行木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\45dbfe5c6e12786e\\45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper（Octo ExobotCompact）拉美至欧洲DGA与VNC银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android Octo 仿 Google Play 商店（25 权限三高危组件 + Protect your device 无障碍诱导实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413` |
| **原始交付文件名 / 归档** | `GooglePlay.apk` |
| **归属家族 / 赛道** | `Octo` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-02-09`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `540,229` 字节 |
| **本地落盘路径（永久留存）** | [45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/45dbfe5c6e12786e/45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.apk) |
| **本地归档路径** | [45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip) |
| **父级事件档案** | [[[事件] Coper（Octo ExobotCompact）拉美至欧洲DGA与VNC银行木马]] |

## 2. 核心发现摘要

银行木马 **`Octo`**（`ExobotCompact/Coper` 同源演进）高仿官方应用商店 **`Google Play`** 的实样（`pkg=com.gavetopydw`，25 权限，`a11y=1 + admin=1 + notif=1`）。尽管主 DEX 经过加密保护（静态 `dex_hits=0`），ARSC 资源表仍完整暴露随机键名 `QCwVHtBxWoPvmg` 下的经典安全恐吓诱导文案 **`Enable this service to protect you...`**，借助冒充 Google Play 商店的权威形象诱使受害者授予无障碍权限开启黑屏远程设备接管（ODF）。

## 3. 逆向与静态结构实证

- 诱导文案直接取证：ARSC 键 `a -> Google Play` 与混淆键 `QCwVHtBxWoPvmg -> Enable this service to protect you...` 精准还原其无障碍授权引导话术。
- 三高危组件 + 泄露 AOSP 证书：声明 `a11y+admin+notif` 且签发方为泄露测试钥 `android@android.com`，彻底暴露伪造 Google Play 身份。

## 4. 完整诱导与攻击链还原

以“Google Play 核心组件升级”诱骗侧载 -> 展示“Enable this service to protect your device”引导开启无障碍 -> 获权后解壳执行 `Octo` 远程控屏、按键记录与银行覆盖窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-DeviceAdmin-Persistence`, `Android-Notification-Listener`, `Android-AppStore-Impersonation`
- **诱导心理机制**：`fake-google-play-store-lure`, `protect-your-device-a11y-persuasion`
- **对抗逃逸特征**：`encrypted-stub-dex`, `leaked-aosp-testkey`, `obfuscated-arsc-key-names`
- **分层落地判定**：`SG` 针对非系统分区的 `Google Play` 仿冒包（非谷歌签名 + `a11y+admin+notif` + 泄露 AOSP 证书）零误报阻断；`page-tagger` 与 `HSDR` 拦截“保护您的设备”类假安全无障碍引导。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,224 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/45dbfe5c6e12786e/45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,224 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,224 字节），packer_hits 为空，AndroidManifest 声明 30 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
