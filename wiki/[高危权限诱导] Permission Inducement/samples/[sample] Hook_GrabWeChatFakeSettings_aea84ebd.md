---
title: "[sample] Hook_GrabWeChatFakeSettings_aea84ebd（2024真机UTG：劫持微信包名+2006悬浮窗高仿系统无障碍列表页+10大厂变脸）"
category: 密码框诱导
platform: Android
family: Hook
sha256: aea84ebd9c1194efa69033231fe055a9fa79f3e740825965ab2767c4f61b0531
first_seen: 2024
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__aea84ebd9c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__aea84ebd9c"
attack_surface: ["android_accessibility", "android_overlay"]
coercion_mechanisms: ["fake_settings_page_lure", "relaunch_loop_on_refusal"]
evasion_techniques: ["package_name_hijack", "base64_embedded_html"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Hook]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Hook_GrabWeChatFakeSettings_aea84ebd（2024真机UTG：劫持微信包名+2006悬浮窗高仿系统无障碍列表页+10大厂变脸）

> **一句话核心结论**：2024 年真机 UTG 实测 Hook 样本，盗用微信包名 `com.tencent.mm` 且设 10 个大厂桌面变脸别名，主界面仅放单空格 `TextView(" ")`，以 `type=2006` 悬浮窗加载内嵌 Base64 高仿系统 `DOWNLOADED SERVICES`（含 Switch Access/TalkBack/OFF）假设置页死循环逼开 `GrabAssistService`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `aea84ebd9c1194efa69033231fe055a9fa79f3e740825965ab2767c4f61b0531` |
| 威胁家族 / 平台 / 年份 | **Hook** / Android / `2024` |
| 包名 / 桌面显示名 | `com.tencent.mm` / `Grab` |
| 宣称伪装品牌 | 包名冒用 com.tencent.mm（微信），图标别名伪装 Facebook / Google Play / Gmail / Contacts / WhatsApp / Youtube / Chrome / Instagram / TikTok / Telegram；引导页冒充 Android 系统『无障碍服务』设置界面 |
| 系统无障碍列表服务名 | `GrabAssistService` |
| 静态可见性 / 来源池 | `clear` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 本地 APK 实体路径 | [Hook__aea84ebd9c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__aea84ebd9c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__aea84ebd9c.apk`, `2,954,695` 字节) |
| 本地真机 UTG 实测目录 | [Hook__aea84ebd9c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__aea84ebd9c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__aea84ebd9c`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用以无界面的 2006 悬浮窗 Activity 加载内嵌 Base64 伪造的『系统无障碍服务列表页』（含 DOWNLOADED SERVICES/Switch Access/TalkBack/OFF 与 Start Accessibility 按钮），点击后跳系统无障碍设置并在其上再叠一层底部高仿浮层，全程无跳过按钮且返回键/onResume 反复重跳，直到开启 GrabAssistService。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 包名与类前缀冒用 com.tencent.mm；2) 10 个 activity-alias 以主流社交/商店图标与标签伪装桌面入口，targetActivity 均指向 Main2；3) 主入口内容视图为 TextView(" ") 单空格，界面空白；4) 引导页 HTML 以 Base64 字符串内嵌，占位符 %Enable_Accessibility_Service% 与 <htm
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_FAKE_SETTINGS_SCREEN`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：完美实证“应用内高仿系统设置列表页 + 跳真设置页后叠加底部浮层”的双重视觉误导范式，单靠静态权限计数极易忽略其伪装界面深度，必须结合 `page-tagger` 高仿系统页识别。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_fake_settings_screen`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_type2006_overlay`, `pixel_cloned_downloaded_services_page`, `refusal_onresume_relaunch_loop`, `overlay_guide_stacked_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`hijacked_wechat_package_name`, `ten_brand_activity_aliases`, `single_space_main_view_blank`, `base64_embedded_fake_settings_html`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 含 SG：单 dex 无壳，静态即可命中无障碍/悬浮窗/设备管理员/短信权限组合与 password、cvv 字符串，但伪装页面文本以 Base64 内嵌，页面语义需解码或运行时才可见。
- **落盘二进制精确校验**：`SHA-256 = aea84ebd9c1194efa69033231fe055a9fa79f3e740825965ab2767c4f61b0531` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__aea84ebd9c.apk)

**实证复核摘要**：该样本是具备无障碍服务、悬浮窗与设备管理员权限组合的 Android APK，MD 记录其以 type=2006 悬浮窗加载 Base64 内嵌假系统设置页诱导开启无障碍，属无障碍权限滥用而非真实密码框钓鱼。静态边界内仅能确认权限与字符串命中，页面伪装语义需解码内嵌 HTML 或真机交互验证。

**本地磁盘实测证据锚点**：
- APK 为单 classes.dex、无 SO、packer_hits 为空、400 条目，静态可解包且无壳保护
- a11y_and_perm_hits 实测含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN、READ/RECEIVE/SEND_SMS、QUERY_ALL_PACKAGES、READ_CONTACTS，ui_pwd_hits 含 password、cvv

**自查纠偏记录（较旧版报告修正项）**：
- 分类标[密码框诱导]，但实测与 MD 均指向无障碍假设置页诱导，无真实密码输入 UI 证据，ui_pwd_hits 仅为字符串命中
- ground_truth 未提供包名/包名簇及 total_dex_bytes 字段，无法核实 MD 所称 com.tencent.mm 包名劫持与 DUP_PKG_CLUSTER 标记
<!-- CLAUDE_AUDIT_END -->
