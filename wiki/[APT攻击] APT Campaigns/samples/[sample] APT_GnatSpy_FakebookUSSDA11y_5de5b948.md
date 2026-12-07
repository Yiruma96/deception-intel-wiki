---
title: "[sample] APT_GnatSpy_FakebookUSSDA11y_5de5b948（Arid Viper GnatSpy：包名com.fakebook零应用内引导+系统无障碍描述写MeetMe免费诱饵窃USSD）"
category: APT攻击
platform: Android
family: GnatSpy
sha256: 5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141
first_seen: 2017
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GnatSpy__5de5b948ae.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GnatSpy__5de5b948ae"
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
# [sample] APT_GnatSpy_FakebookUSSDA11y_5de5b948（Arid Viper GnatSpy：包名com.fakebook零应用内引导+系统无障碍描述写MeetMe免费诱饵窃USSD）

> **一句话核心结论**：**Arid Viper GnatSpy** 实测样本（包名直白命名 `com.fakebook`），应用、入口与无障碍描述呈现“App System Installer / Facebook / MeetMe App”三重割裂，应用内零无障碍教学页，把诱导语 `Turn on this service for free using MeetMe App` 埋入系统列表描述，获权后截获 USSD 弹窗窃取本机号码并自动按 BACK 隐藏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141` |
| 威胁家族 / 平台 / 年份 | **GnatSpy** / Android / `2017` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.fakebook` / `App System Installer` |
| 宣称伪装品牌 | Facebook（入口 Activity label 与登录界面仿冒）/ MeetMe App（无障碍描述宣称）/ GooglePlay、Messenger、Instagram、WhatsApp（假更新弹窗） |
| 系统无障碍列表服务名 | `com.fakebook.services.GetNumberUSSDService，系统列表描述为 "You should Turn on this service for free using MeetMe App."（无独立 label，显示为服务名）` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号]] |
| 本地 APK 实体路径 | [GnatSpy__5de5b948ae.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GnatSpy__5de5b948ae.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GnatSpy__5de5b948ae.apk`, `4,499,152` 字节) |
| 本地真机 UTG 实测目录 | [GnatSpy__5de5b948ae](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GnatSpy__5de5b948ae) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GnatSpy__5de5b948ae`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：该应用不在自己页面里教用户开无障碍，而是把“Turn on this service for free using MeetMe App”写进系统无障碍列表的服务描述，冷启动仅静默 startService 加 240 秒闹钟拉活，授权后由无障碍服务截获 USSD 弹窗自动 BACK 关闭并窃取本机号码。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：三重身份错配：应用 label "App System Installer"、入口 Activity label "Facebook"、无障碍描述宣称 "MeetMe App"，而 config_service.xml 的 packageNames 指向无关的 com.times.ussd；多个 dialog 型 Activity（Fb_dialog/FbM_dialog/
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：实证将诱导文案完全外包给系统无障碍设置列表自身的 `android:description` 字段，从而规避对应用内引导页的动态检测。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_ussd_number_theft`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`system_a11y_description_only_lure_no_inapp_guide`, `multi_brand_fake_update_dialogs`
- **对抗规避手法（`evasion_techniques`）**：`triple_identity_mismatch_installer_facebook_meetme`, `silent_ussd_popup_back_dismissal`, `240s_alarm_keepalive`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,925,656 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GnatSpy__5de5b948ae.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,925,656 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,925,656 字节），packer_hits 为空，AndroidManifest 声明 29 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
