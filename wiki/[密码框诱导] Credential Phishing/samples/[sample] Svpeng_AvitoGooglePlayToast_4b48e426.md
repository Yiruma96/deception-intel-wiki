---
title: "[sample] Svpeng_AvitoGooglePlayToast_4b48e426（真机UTG：Avito外壳10秒俄语Toast引导开Google Play无障碍+onActivityResult死循环）"
category: 密码框诱导
platform: Android
family: Svpeng
sha256: 4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123
first_seen: 2019
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Svpeng__4b48e4268b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Svpeng__4b48e4268b"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Svpeng]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Svpeng_AvitoGooglePlayToast_4b48e426（真机UTG：Avito外壳10秒俄语Toast引导开Google Play无障碍+onActivityResult死循环）

> **一句话核心结论**：真机 UTG 实测 Svpeng 样本（桌面冒充俄罗斯分类平台 `Avito`），无界面权限门串行索取无障碍/默认短信/设备管理器/悬浮窗，借 10 秒俄语 Toast 诱导用户在系统列表开启冒名为 `Google Play` 的服务并在 `onActivityResult` 死循环重跳，获权瞬间自动点确默认短信并压制卸载。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123` |
| 威胁家族 / 平台 / 年份 | **Svpeng** / Android / `2019` |
| 包名 / 桌面显示名 | `com.ufotosoft.justshot` / `Avito` |
| 宣称伪装品牌 | Google Play（无障碍服务名）/ Avito（俄罗斯分类信息平台） |
| 系统无障碍列表服务名 | `Google Play` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏]] |
| 本地 APK 实体路径 | [Svpeng__4b48e4268b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Svpeng__4b48e4268b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Svpeng__4b48e4268b.apk`, `272,460` 字节) |
| 本地真机 UTG 实测目录 | [Svpeng__4b48e4268b](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Svpeng__4b48e4268b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Svpeng__4b48e4268b`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：无界面权限门 Activity 串行检查无障碍/默认短信/设备管理员/悬浮窗，用 10 秒俄语 Toast 指使用户在系统无障碍列表中开启名为 Google Play 的服务，拒权后在 onActivityResult 中无限重跳 ACCESSIBILITY_SETTINGS，获权后自动确认短信默认弹窗并压制卸载。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 直接冒用 Google Play 品牌；android:description 完全缺失，系统无障碍列表项无任何用途说明；accessibility-service 的 settingsActivity 指向不存在的 com.example.root.myapplication.MainActivity；包名/类名批量伪造为 com.gameloft.android.A
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_RESTRICTED_SETTINGS_COACHING`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：典型“Toast 气泡充当设置页引导浮层 + 无界面权限门串行剥夺”范式，且验证了非 Google 包名冒用 `Google Play` 作为无障碍服务标签的极高静态区分度。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_default_sms`, `android_device_admin`, `android_overlay`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`headless_permission_gate_activity`, `10s_russian_toast_coaching_over_settings`, `onactivityresult_infinite_relaunch_loop`, `auto_confirm_default_sms_after_grant`
- **对抗规避手法（`evasion_techniques`）**：`google_play_a11y_service_impersonation`, `missing_a11y_description`, `fake_template_settings_activity`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 536,860 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Svpeng__4b48e4268b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 536,860 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 536,860 字节），packer_hits 为空，AndroidManifest 声明 19 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
