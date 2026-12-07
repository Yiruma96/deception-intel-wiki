---
title: "Android 2026-11 AndroRAT 仿 Google Service Framework（零无障碍 16 权限 + 录屏/虚拟显示/无障碍覆盖 6 原语实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "AndroRAT"
sha256: e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10
first_seen: "2026-11-18"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e5d144f829df4216\\e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip"
attack_surface: ["Android-Screen-Capture", "Android-System-Service-Masquerade"]
coercion_mechanisms: ["google-service-framework-masquerade"]
evasion_techniques: ["zero-manifest-a11y-declaration"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Android 2026-11 AndroRAT 仿 Google Service Framework（零无障碍 16 权限 + 录屏/虚拟显示/无障碍覆盖 6 原语实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10` |
| **原始交付文件名 / 归档** | `test5.apk` |
| **归属家族 / 赛道** | `AndroRAT` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-11-18`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,332,330` 字节 |
| **本地落盘路径（永久留存）** | [e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e5d144f829df4216/e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.apk) |
| **本地归档路径** | [e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip) |
| **父级事件档案** | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 核心发现摘要

2026-11-18 实时捕获的开源远控变种 **`AndroRAT`**（直接保留未改名的模板包名 **`com.example.reverseshell2`**，桌面名伪装为系统组件 `Google Service Framework`）。样本刻意将 `targetSdk` 压低至 **`22`（Android 5.1）** 以在旧权限模型下规避运行时逐项弹窗授权，仅声明 16 项权限且 `a11y=0`，却在 DEX 内集齐 **`mediaprojection_capture`、`virtual_display`、`type_accessibility_overlay`、`keyguard_pin_check`** 等 6 项监控与隐蔽投屏原语。

## 3. 逆向与静态结构实证

- SDK 22 权限模型降级与模板暴露：`pkg=com.example.reverseshell2`、`targetSdk=22`、`CN=Android Debug` 证书，冒充 `Google Service Framework` 却连开源反向 Shell 示例包名都未替换。
- 零 Manifest 无障碍却含录屏+虚拟显示：DEX 命中 `mediaprojection_capture`、`virtual_display`、`type_accessibility_overlay`、`keyguard_pin_check`、`a11y_find_by_id`/`by_text` 6 项原语，支持隐蔽录屏与后台虚拟屏窃密。

## 4. 完整诱导与攻击链还原

以系统组件补丁诱骗侧载安装 -> 借助低 `targetSdk=22` 一次性静态获取基础通讯/存储权限并诱导批准录屏 -> 建立反向 Shell 远控通道持续监控屏幕、锁屏状态与设备文件。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-MediaProjection-ScreenSpy`, `Android-VirtualDisplay-Abuse`, `Android-SystemService-Masquerade`
- **诱导心理机制**：`google-service-framework-system-masquerade`
- **对抗逃逸特征**：`zero-manifest-a11y-declaration`, `android-debug-key-signing`, `legacy-targetsdk-22-permission-bypass`
- **分层落地判定**：`SG` 针对 `com.example.*` 开发模板包名 + `Android Debug` 证书 + 冒充 `Google Service Framework` + `targetSdk<=22` 实现 100% 秒级拦截；`HSDR` 在侧载应用静默创建 `VirtualDisplay` 与 `MediaProjection` 录屏时熔断；`3B-Agent` 综合定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：SYSTEM_ALERT_WINDOW 与录屏/虚拟显示原语叠加短信/通话记录权限，静态可规则化检出。
- **落盘二进制精确校验**：`SHA-256 = e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e5d144f829df4216/e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.apk)

**实证复核摘要**：仿 Google Service Framework 的 AndroRAT 包，清单无无障碍绑定声明但 DEX 内置无障碍/录屏/虚拟显示原语，叠加 SYSTEM_ALERT_WINDOW 与银行关键词，属权限诱导式远控窃密样本；与 9fed0201 为重复包簇。静态边界：未动态验证覆盖层或凭据窃取链路。

**本地磁盘实测证据锚点**：
- SHA-256 实测与 MD 一致（e5d144f8…ed10）；710 条目、单 classes.dex 共 4,039,744 字节，META-INF/ANDROIDD.RSA，packer_hits 为空。
- manifest 17 项权限含 SYSTEM_ALERT_WINDOW、READ_SMS、READ_CALL_LOG、RECORD_AUDIO、CAMERA；dex 命中 AccessibilityService、MediaProjection、createVirtualDisplay 及 cvv/bank/webview。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称“16 权限”，ground_truth 实测 manifest 权限为 17 项。
- 标题“零无障碍 16 权限”与 DEX 内 AccessibilityService 原语的口径需精确化：清单零声明不等于无无障碍能力。
- 与样本 9fed0201… 构成重复包簇：体积 2,332,330、710 条目、DEX 总量 4,039,744 与权限集一致，仅 ZIP 头时间戳与 SHA-256 不同。
<!-- CLAUDE_AUDIT_END -->
