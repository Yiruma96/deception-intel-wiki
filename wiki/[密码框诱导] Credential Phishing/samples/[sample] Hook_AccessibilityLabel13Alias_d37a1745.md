---
title: "[sample] Hook_AccessibilityLabel13Alias_d37a1745（2024真机UTG：无障碍服务直命名为Accessibility+13个休眠品牌别名+单空格界面）"
category: 密码框诱导
platform: Android
family: Hook
sha256: d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__d37a174544.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__d37a174544"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Hook]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hook_AccessibilityLabel13Alias_d37a1745（2024真机UTG：无障碍服务直命名为Accessibility+13个休眠品牌别名+单空格界面）

> **一句话核心结论**：2024 年真机 UTG 实测 Hook 样本（`HOOK`），直接把无障碍服务命名为系统通用词 **`Accessibility`** 混淆视听，内置多达 **13 个**默认禁用品牌图标别名，冷启动将主界面替换为单空格 `TextView` 后以全屏 JS 浮层与 2–3 秒 `PendingIntent` 强逼开启。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8` |
| 威胁家族 / 平台 / 年份 | **Hook** / Android / `2024` |
| 包名 / 桌面显示名 | `com.yogadisodoxatuse.fapeze` / `HOOK` |
| 宣称伪装品牌 | 系统无障碍授权引导（伪装为“需重新开关一次无障碍权限”的常规设置提示），运行期可切换为 Facebook / Google Play / Gmail / Contacts / WhatsApp / Youtube / Chrome / Instagram / TikTok / Telegram 等品牌图标 |
| 系统无障碍列表服务名 | `Accessibility` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 本地 APK 实体路径 | [Hook__d37a174544.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__d37a174544.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__d37a174544.apk`, `1,144,704` 字节) |
| 本地真机 UTG 实测目录 | [Hook__d37a174544](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__d37a174544) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__d37a174544`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用冷启动即把界面替换成一个空格 TextView，随即直跳系统无障碍设置页并在其上叠加全屏 JS WebView 引导遮罩，同时每 2~3 秒用 PendingIntent 重拉自身形成无取消入口的强制开启循环。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务类名与包名全量随机化（com.vuraxafixihi.paferazo.suhuzulexoliro.cabobohadamino），与包名 com.yogadisodoxatuse.fapeze 完全无关；13 个 enabled=false 的 activity-alias 预置 Facebook/Google Play/Gmail/WhatsApp/Chrome/Instag
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`LURE_DISMISS_SYSTEM_WARNING`
- **个案关键洞察**：将恶意无障碍条目直接命名为系统类别词 `Accessibility` 是极具迷惑性的清单混淆策略，可直接在 `SG` 层将通用系统能力词作为第三方无障碍服务名列为高危告警。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`generic_accessibility_system_label_spoof`, `fullscreen_js_webview_overlay_on_settings`, `pendingintent_2s_3s_self_relaunch`
- **对抗规避手法（`evasion_techniques`）**：`13_disabled_brand_activity_aliases`, `single_space_textview_blank_ui`, `cross_package_randomized_service_class`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,525,024 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__d37a174544.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,525,024 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,525,024 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS。
<!-- CLAUDE_AUDIT_END -->
