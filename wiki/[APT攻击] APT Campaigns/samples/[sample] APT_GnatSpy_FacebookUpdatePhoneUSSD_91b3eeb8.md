---
title: "[sample] APT_GnatSpy_FacebookUpdatePhoneUSSD_91b3eeb8（Arid Viper GnatSpy：假Facebook Update不可取消Snackbar索权+监听com.android.phone窃号）"
category: APT攻击
platform: Android
family: GnatSpy
sha256: 91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04
first_seen: 2017
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GnatSpy__91b3eeb8ba.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GnatSpy__91b3eeb8ba"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, APT攻击, GnatSpy]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: local_android_pool
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_GnatSpy_FacebookUpdatePhoneUSSD_91b3eeb8（Arid Viper GnatSpy：假Facebook Update不可取消Snackbar索权+监听com.android.phone窃号）

> **一句话核心结论**：同期 **GnatSpy** 变体（`com.facebookupdate`，`Facebook Update`，伪造 `© 2017–2018 Facebook Inc.` 版权与 Messenger/Instagram/WhatsApp 假更新弹窗），拒权即弹不可取消 Snackbar 持续逼权，借系统无障碍说明宣称“为免费使用 Facebook 应开启”，实则专听 `com.android.phone` 窃取本机号码。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04` |
| 威胁家族 / 平台 / 年份 | **GnatSpy** / Android / `2017` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.facebookupdate` / `Facebook Update` |
| 宣称伪装品牌 | Facebook / Facebook Inc.（含 © 2017–2018 Facebook Inc.、Messenger/Instagram/WhatsApp/GooglePlay 假更新弹窗） |
| 系统无障碍列表服务名 | `Facebook Update（服务未声明 android:label，系统无障碍列表回退显示应用名；说明文字为“You should Turn on this service for free using Facebook App.”）` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号]] |
| 本地 APK 实体路径 | [GnatSpy__91b3eeb8ba.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GnatSpy__91b3eeb8ba.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GnatSpy__91b3eeb8ba.apk`, `2,894,394` 字节) |
| 本地真机 UTG 实测目录 | [GnatSpy__91b3eeb8ba](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GnatSpy__91b3eeb8ba) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GnatSpy__91b3eeb8ba`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：该应用不在应用内做任何引导页或跳转，而是伪装成 Facebook 更新器，冷启动强制索取高危权限、拒权即弹不可取消 Snackbar 反复索要，并把无障碍服务的系统说明写成“为免费使用 Facebook 应开启此服务”，实际用于读取 com.android.phone 弹窗窃取本机号码。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务未设 android:label，列表中直接呈现应用名“Facebook Update”，与 Facebook 官方无签名/域名关联；2) config_service.xml 的 settingsActivity 指向不存在的 com.example.android.accessibility.ServiceSettingsActivity，伪造设置入口；
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：精准复现 GnatSpy 跨伪装品牌（MeetMe/Facebook）一致的 USSD 窃号模块与 `com.example.android.accessibility` 模板残留。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_ussd_number_theft`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`non_cancelable_snackbar_permission_nag`, `free_facebook_a11y_description_lure`
- **对抗规避手法（`evasion_techniques`）**：`fake_facebook_inc_copyright_impersonation`, `broken_example_settings_activity`, `targeted_com_android_phone_a11y_scope`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 4,727,444 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GnatSpy__91b3eeb8ba.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 4,727,444 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 4,727,444 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
