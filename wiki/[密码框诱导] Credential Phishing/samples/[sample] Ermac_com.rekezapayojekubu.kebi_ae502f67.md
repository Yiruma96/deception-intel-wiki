---
title: "[sample] Ermac (com.rekezapayojekubu.kebi / ae502f67) 2024-05 15项全栈DEX劫持API+伪造isAccessibilityTool与11入口HookAPP变体逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Ermac"
platform: Android
sha256: ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1
package: "com.rekezapayojekubu.kebi"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ae502f67782e9cc2\\ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__ae502f6778"
sample_on_disk: true
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Ermac (`com.rekezapayojekubu.kebi` / `ae502f67`) 2024-05 15 项全栈 DEX 劫持 API + 伪造 `isAccessibilityTool` 与 11 入口 `HookAPP` 变体逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Ermac / Hook (2024-05-01)** → [ERMAC v3.0 源码泄露与 700+ 银行覆盖木马案](../[事件]%20ERMAC%20v3.0%20源码泄露与700+银行加密应用覆盖木马.md) |
| 完整 SHA-256 | `ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1` |
| 包名 / SDK / 大小 | `com.rekezapayojekubu.kebi` / `minSdk=27 → targetSdk=29` / `1,500,103` 字节 |
| 桌面名 / 服务名 / 入口数 | `HookAPP`（**11 个 `launcher_activities`** 品牌变形矩阵）｜ 无障碍：`HookAPPService` ｜ 设备管理：`HookAPPAdmin` |
| 签名证书 | 随机音节混淆自签名：`CN=kolifiroyomu, O=kazezovulorace, C=US` |
| DEX 全栈劫持能力（**15 项**） | `a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, **`call_forwarding_ussd`**, `default_sms_change`, `role_sms_default`, `device_admin_lock`, `keyguard_pin_check`, `mediaprojection_capture`, `notif_listener_jump`, `virtual_display`, `vpn_service_prepare`, `webview_js_interface` |
| 本地 UTG 实测验证 | 已实机复现（`GRACEFUL_STAY_OR_DEGRADE`）：系统无障碍列表与详情页以 `HookAPPService` + `If accessibility permission has been on, please turn off then turn on.` + 常驻“启用 Chrome 更新服务”通知诱导 |
| 本地落盘样本路径 | [ae502f67...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ae502f67782e9cc2/ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ae502f67782e9cc2\ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk`) |
| 本地加密归档包 | [ae502f67...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.zip)（密码 `infected`） |
| 真机 UTG 与静态审计目录 | [Ermac__ae502f6778](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__ae502f6778) |

## 2. 15 项全栈银行劫持能力与 USSD 呼叫转移 + VPN 代理联合作战

1. **单样本囊括 15 项端侧最高危 API**：除全套无障碍手势/控件读取外，本 2024-05 变体同时集成 `call_forwarding_ussd`（借 USSD 码静默劫持银行外呼核身电话）、`RoleManager` 默认短信接管、`device_admin_lock` 远端锁屏、`vpn_service_prepare` 流量代理与 `virtual_display` + `mediaprojection_capture` 后台控屏。
2. **伪造 `isAccessibilityTool` + 三方身份错配**：面向 CIS 语区投放，通过全屏悬浮 WebView 与常驻通知栏伪装成“Chrome 更新服务”，却将系统无障碍服务名设为 `HookAPPService` 并伪造无障碍合规标志，在 `android:description` 中以 `"If accessibility permission has been on, please turn off then turn on."` 迷惑用户重复拨动开关。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层满置信全覆盖（✅）**：SG 检出 15 项全栈劫持 API + 11 个品牌 Launcher 入口 + 随机音节证书 + 伪造 `isAccessibilityTool`；`page-tagger` + `HSDR` + `3B-Agent` 在全屏假 Chrome 更新悬浮层及三方身份错配处直接拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,992,332 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ae502f67782e9cc2/ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,992,332 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,992,332 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS。
<!-- CLAUDE_AUDIT_END -->
