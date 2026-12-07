---
title: "[sample] Android_BotApp_2026SDK36_RestrictedBypass_94503731（2026首份Android 16/SDK 36实样BotApp：Blokada VPN俄语错拼避检+显式注入绕过受限设置按钮）"
category: 高危权限诱导
platform: Android
family: BotApp-SDK36-2026
sha256: 9450373187894925be70cc62b7d91adefda11b369e39c524f8cb6fad7e6302d8
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__9450373187.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Unattributed__9450373187"
source_pool: Pool03_StaticOnly
package_name: "pgurou.iyqbx.jjzbszxo"
year: 2026
target_sdk: 36
permission_count: 15
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_BotApp_2026SDK36_RestrictedBypass_94503731（2026首份Android 16/SDK 36实样BotApp：Blokada VPN俄语错拼避检+显式注入绕过受限设置按钮）

> **一句话画像**：本库捕获的首份 **2026 年 Android 16（`targetSdk=36`）** 15 权限实样（`pgurou.iyqbx.jjzbszxo` / `BotApp`）：桌面名 `BotApp`、服务名 `MyAccessibility`、俄语本地 HTML 引导页 **`Blokada VPN`** 三者割裂，页面故意拼错俄语高危词（`доступоочип`、`рузной`、`ограничениэ`）规避正则，并专门内置**“绕过限制（Bypass Restrictions）”按钮**直导应用详情页解除 Android 13–16 受限设置封锁，未获权即每 15 秒推送通知施压。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `9450373187894925be70cc62b7d91adefda11b369e39c524f8cb6fad7e6302d8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `BotApp-SDK36-2026` |
| 包名 / 年份 / `targetSdk` / 权限数 | `pgurou.iyqbx.jjzbszxo` / `2026` / `SDK 36` / `15 项` |
| 桌面显示名 / 无障碍列表服务名 | `BotApp` / `MyAccessibility` |
| 签名证书主题（APK 深度解析） | `Common Name: Builder, Organizational Unit: Development, Organization: AppBuilder, Locality: City, State/Province: State, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `296,096` 字节 |
| 本地 APK 实体路径 | [Unattributed__9450373187.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__9450373187.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__9450373187.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Unattributed__9450373187/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Unattributed__9450373187`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **面向 Android 16 受限设置的显式“绕过限制”教唆流实证**：故意错拼核心词对规则型 WAF 具有极强穿透力，但 `3B-Agent` 对俄语变体语义与“应用详情页解除受限设置”视觉流程仍具备稳健泛化能力。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：桌面名 BotApp、无障碍服务名 MyAccessibility、引导页 Blokada VPN 三者互不一致；android:description 为空，系统无障碍列表无任何用途说明；HTML 内多处刻意拼写错乱（доступоочип、рузной、ограничениэ）疑似规避关键词检测；启动 Activity 使用 Theme.NoDisplay 静默转发；H
- **核心申请链摘要**：以「Blokada VPN 广告拦截」伪装的俄语本地 HTML 全屏页（无取消/返回键被吞）一键跳无障碍设置，并在系统拦截时注入「绕过限制」按钮把用户送去应用详情页解除受限设置，未获权则每15秒推送通知施压。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk36_restricted_settings_bypass_guide, android_webview_fullscreen_vpn_lure`
  - 诱导/胁迫机制：`fake_blokada_vpn_back_swallowing_html, explicit_bypass_restrictions_appinfo_button, 15s_notification_spam_coercion`
  - 规避与对抗特征：`targetsdk_36_android_16_15_perms, deliberate_russian_typos_evading_keywords, three_way_identity_split_botapp_myaccessibility_blokada`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 225,044 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9450373187894925be70cc62b7d91adefda11b369e39c524f8cb6fad7e6302d8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__9450373187.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 225,044 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 225,044 字节），packer_hits 为空，AndroidManifest 声明 17 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, SEND_SMS, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
