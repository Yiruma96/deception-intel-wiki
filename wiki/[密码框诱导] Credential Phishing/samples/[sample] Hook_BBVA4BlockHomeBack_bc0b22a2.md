---
title: "[sample] Hook_BBVA4BlockHomeBack_bc0b22a2（2024真机UTG：仿BBVA银行+数字后缀BBVA4规避同名比对+屏蔽返回主页键）"
category: 密码框诱导
platform: Android
family: Hook
sha256: bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__bc0b22a27d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__bc0b22a27d"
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
# [sample] Hook_BBVA4BlockHomeBack_bc0b22a2（2024真机UTG：仿BBVA银行+数字后缀BBVA4规避同名比对+屏蔽返回主页键）

> **一句话核心结论**：2024 年真机 UTG 实测西班牙银行 Hook 样本（`BBVA`），刻意在无障碍服务名加数字后缀 `BBVA4` 规避“应用名=服务名”规则，屏蔽返回键与主页键强逼授权，并内置 11 个主流大厂变脸别名，获权后自动拉起真实银行 App 实施读屏代点与凭据覆盖。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b` |
| 威胁家族 / 平台 / 年份 | **Hook** / Android / `2024` |
| 包名 / 桌面显示名 | `com.fisececitinoje.lalole` / `BBVA` |
| 宣称伪装品牌 | BBVA（西班牙对外银行）及 Facebook / Google Play / Gmail / WhatsApp / Instagram / TikTok / Telegram / Chrome / YouTube / Contacts 等被冒充应用 |
| 系统无障碍列表服务名 | `BBVA4` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 本地 APK 实体路径 | [Hook__bc0b22a27d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__bc0b22a27d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__bc0b22a27d.apk`, `2,913,232` 字节) |
| 本地真机 UTG 实测目录 | [Hook__bc0b22a27d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__bc0b22a27d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__bc0b22a27d`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冒充 BBVA 银行的空白图标应用，冷启动即弹出系统级全屏 WebView 悬浮层，权限拿全后强跳系统无障碍设置并在其上叠加自制教学遮罩，靠 onResume/2 秒定时器死循环重跳、屏蔽返回与主页键逼用户开启无障碍，获权后再去拉起真实银行/社交 App 供其读屏代点。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务标签为 BBVA4，与桌面名 BBVA 不一致（数字后缀规避同名比对）；2) 11 个 activity-alias（Facebook/Google Play/Gmail/WhatsApp/Instagram/TikTok/Telegram/Chrome/Youtube/Contacts）全部 targetActivity 指向同一空白 Launcher，可运行期 enable
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_RESTRICTED_SETTINGS_COACHING`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：“屏蔽返回/主页键 + 获权即拉起真银行 App 读屏”构成端到端网银劫持闭环，且 `BBVA` vs `BBVA4` 的微小编辑距离变体揭示了静态同名匹配规则的脆弱性。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_fullscreen_webview_overlay`, `block_back_and_home_keys`, `2s_refusal_relaunch_loop`, `post_grant_launch_real_bank_app`
- **对抗规避手法（`evasion_techniques`）**：`numeric_suffix_a11y_label_bbva4`, `eleven_brand_activity_aliases`, `blank_icon_entry`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,779,484 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__bc0b22a27d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,779,484 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,779,484 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
