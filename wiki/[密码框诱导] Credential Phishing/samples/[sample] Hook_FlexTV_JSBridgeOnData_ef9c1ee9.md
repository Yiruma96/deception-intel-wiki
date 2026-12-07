---
title: "[sample] Hook_FlexTV_JSBridgeOnData_ef9c1ee9（2024真机UTG池01：FlexTV外壳经Android.onData JS桥拉起设置并压栈WebView条）"
category: 密码框诱导
platform: Android
family: Hook
sha256: ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__ef9c1ee9c0.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__ef9c1ee9c0"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 密码框诱导, Hook]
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
# [sample] Hook_FlexTV_JSBridgeOnData_ef9c1ee9（2024真机UTG池01：FlexTV外壳经Android.onData JS桥拉起设置并压栈WebView条）

> **一句话核心结论**：2024 年真机 UTG 实测 Hook 样本（`FlexTV` 影视壳），主入口为透明单空格页，借本地 HTML 与 `Android.onData` JS 桥拉起系统无障碍页并叠加悬浮 WebView 引导条、2 秒死循环重跳，内含 Facebook/Google/WhatsApp 等多品牌变脸别名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830` |
| 威胁家族 / 平台 / 年份 | **Hook** / Android / `2024` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `com.gohaxacupumasa.kipo` / `FlexTV` |
| 宣称伪装品牌 | FlexTV（视频/影视播放器，桌面图标与无障碍服务标签同名） |
| 系统无障碍列表服务名 | `FlexTV` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 本地 APK 实体路径 | [Hook__ef9c1ee9c0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__ef9c1ee9c0.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__ef9c1ee9c0.apk`, `2,934,135` 字节) |
| 本地真机 UTG 实测目录 | [Hook__ef9c1ee9c0](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__ef9c1ee9c0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__ef9c1ee9c0`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以视频应用 FlexTV 为壳，冷启动直接进入内嵌 HTML 的 WebView 引导页，经 JS 桥 Android.onData 拉起系统无障碍设置，并在设置页上叠加悬浮 WebView 引导条、每 2 秒重跳形成拒权循环，直至拿到可读屏/可注入/可手势的全量无障碍服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：启动Activity内容仅为单空格 TextView 的透明主题页，用户看不到任何业务界面；无障碍 description 只写'如已开启请关掉再打开'，隐瞒读屏/按键记录/界面遮挡能力；Manifest 内置 Facebook、Google Play、Gmail、Contacts、WhatsApp、Youtube、Chrome、Instagram 等十余个 enabled
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：清晰呈现短剧/流媒体热点词（`FlexTV`）如何被 Hook 家族即时借壳用于银行覆盖层分发。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_local_html_js_bridge_jump`, `overlay_webview_bar_on_settings`, `2s_refusal_relaunch_loop`
- **对抗规避手法（`evasion_techniques`）**：`single_space_transparent_launcher`, `turn_off_then_on_misleading_desc`, `multi_brand_activity_aliases`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,778,380 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__ef9c1ee9c0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,778,380 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,778,380 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
