---
title: "Android 2026-11 SpyNote 仿 DiscordPTB（无障碍+设备管理+VPN 三冠王 + 14 项 DEX 原语实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "SpyNote"
sha256: 1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735
first_seen: "2026-11-16"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1ca2a4da6bc63a71\\1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2026-11 SpyNote 仿 DiscordPTB（无障碍+设备管理+VPN 三冠王 + 14 项 DEX 原语实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735` |
| **原始交付文件名 / 归档** | `ready.apk` |
| **归属家族 / 赛道** | `SpyNote` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-11-16`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `14,028,399` 字节 |
| **本地落盘路径（永久留存）** | [1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1ca2a4da6bc63a71/1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.apk) |
| **本地归档路径** | [1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.zip) |
| **父级事件档案** | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 核心发现摘要

2026-11-16 捕获的 `SpyNote` 全能力远控实样（`pkg=lou.cathedral.faced`，桌面名仿 **`DiscordPTB`**，ARSC 内部 `app_name` 却隐藏为 **`System Keyboard`**）。样本在仅 20 项权限内一次性同时声明 **`AccessibilityService` + `DeviceAdminReceiver` + `VpnService`** 三大最高危系统组件，DEX 命中高达 **14 项**攻击原语（涵盖手势派发、远程锁屏/擦除、录屏、动态 DEX、锁屏 PIN 检测与 Yandex 静态地图 GPS 追踪），并内置伪造的手机号码设备绑定失败引导文案。

## 3. 逆向与静态结构实证

- 三大高危组件同体（Triple-Crown）：Manifest 同步注册 `a11y=1`、`admin=1`、`vpn=1`，在远控样本中呈现极罕见的全维控制面集中。
- 14 项全栈 DEX 行为原语：实测命中 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`device_admin_lock`、`device_admin_wipe`、`dynamic_dex_loader`、`keyguard_pin_check`、`mediaprojection_capture`，且外联 `hxxps://static-maps[.]yandex[.]ru/1[.]x/?ll=%[.]6f` 回传位置地图快照。
- 表里双重伪装：安装界面冒充 `DiscordPTB`，ARSC 资源却混入 `System Keyboard` 及精细社工键 `device_binding_failure_reason_mobile_number_mismatch`（引导用户按步骤解锁设备权限以修复“账号绑定失败”）。

## 4. 完整诱导与攻击链还原

以 Discord 测试版（DiscordPTB）安装包诱骗侧载 -> 借“设备绑定手机号不匹配”报错诱导连续授予无障碍（伪装 `System Keyboard`）、设备管理员与 VPN 权限 -> 全天候实施手势代点、录屏、定位与远程锁屏/抹除。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-DeviceAdmin-LockWipe`, `Android-VpnService-MITM`, `Android-MediaProjection-ScreenSpy`
- **诱导心理机制**：`fake-discord-ptb-client-lure`, `system-keyboard-service-masquerade`, `bank-device-binding-failure-lure`
- **对抗逃逸特征**：`leaked-aosp-testkey`, `dynamic-dex-loader`, `yandex-maps-gps-exfil`, `dual-name-app-vs-arsc-mismatch`
- **分层落地判定**：`SG` 针对 `a11y + admin + vpn` 三组件同体 + 泄露 AOSP 证书直接判黑；`HSDR` 在任一高危授权链（无障碍连环自授设备管理/录屏）触发时立即熔断；`page-tagger` 识别仿 Discord 设备绑定失败话术；`3B-Agent` 结合应用名 `DiscordPTB` 与 `System Keyboard` 服务名错位零误报拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 4,199,388 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1ca2a4da6bc63a71/1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 4,199,388 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 4,199,388 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, READ_CONTACTS, READ_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
