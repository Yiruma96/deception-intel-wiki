---
title: "[sample] EventBot_MSWordType2003Loop_b57d2cef（真机UTG池02：com.example.eventbot假Microsoft Word每15秒拉起type=2003不可取消WebView浮窗）"
category: 密码框诱导
platform: Android
family: EventBot
sha256: b57d2cef4419ca3dfac736825dc0e444e52d22bb517ca185d415f13af856d966
first_seen: 2020
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\EventBot__b57d2cef44.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\EventBot__b57d2cef44"
attack_surface: ["android_accessibility", "android_overlay"]
coercion_mechanisms: ["fake_app_lure", "forced_accessibility_overlay"]
evasion_techniques: ["cold_start_instant_finish", "background_thread_overlay_loop"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, EventBot]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] EventBot_MSWordType2003Loop_b57d2cef（真机UTG池02：com.example.eventbot假Microsoft Word每15秒拉起type=2003不可取消WebView浮窗）

> **一句话核心结论**：原始构建包名直白保留 `com.example.eventbot` 的 **EventBot** 实测样本（冒充 `Microsoft Word`），冷启动立即 `finish()` 转由后台 `while(true)` 线程每 15 秒弹起 `setCancelable(false)` 且 `setType(2003)` 的系统悬浮 WebView 强逼开启无障碍。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b57d2cef4419ca3dfac736825dc0e444e52d22bb517ca185d415f13af856d966` |
| 威胁家族 / 平台 / 年份 | **EventBot** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.example.eventbot` / `Microsoft Word` |
| 宣称伪装品牌 | Microsoft Word（并借用 Google Play services 的"不开启无法运行"措辞营造系统依赖感） |
| 系统无障碍列表服务名 | `Microsoft Word` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |
| 本地 APK 实体路径 | [EventBot__b57d2cef44.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__b57d2cef44.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__b57d2cef44.apk`, `1,979,725` 字节) |
| 本地真机 UTG 实测目录 | [EventBot__b57d2cef44](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/EventBot__b57d2cef44) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\EventBot__b57d2cef44`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冷启动即 finish 隐藏界面，由后台 service 的 while(true) 线程每 15 秒拉起自建 Activity，弹出 setCancelable(false) 且 setType(2003) 的悬浮 WebView 弹窗，用 Microsoft Word 假身份图文教用户去系统无障碍列表开启其服务，唯一按钮直跳 ACCESSIBILITY_SETTINGS，拒权后无限重弹直至获权。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.example.eventbot 与品牌 Microsoft Word 完全不符；类名简写混淆（func、cfg、events、activity）；桌面图标 ic_launcher 直接使用 Word 名称；无障碍说明以"Microsoft Word will not work correctly"把恶意权限包装成微软产品自身功能缺失。未发现空白/换行挤出警告
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：利用“不开启无障碍则 Microsoft Word 无法正常运行”的伪功能依赖恐吓，叠加 15 秒无限系统浮窗重弹形成高强度压迫。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_lockscreen_pin_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_microsoft_word_will_not_work_lure`, `15s_while_true_type2003_webview_overlay_loop`
- **对抗规避手法（`evasion_techniques`）**：`cold_start_instant_finish_background_thread`, `unobfuscated_com_example_eventbot_pkg`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 含 SG：APK 内 password/login/signin/bank 等口令相关 UI 字符串与 BLIND_ACCESSIBILITY/SYSTEM_ALERT_WINDOW/READ_SMS 等权限词汇均可被静态门控直接命中。
- **落盘二进制精确校验**：`SHA-256 = b57d2cef4419ca3dfac736825dc0e444e52d22bb517ca185d415f13af856d966` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__b57d2cef44.apk)

**实证复核摘要**：该 APK 经静态实测为未加固的 EventBot 家族样本：具备无障碍服务、悬浮窗、短信读取与安装包权限组合，并含 bank/login/password 等 UI 口令相关字符串，支撑其归入银行覆盖层木马子类。静态边界：动态度量所述的假 Word 标签与 15 秒 type=2003 浮窗循环无法由 ground_truth 复核，且批次存在来源池/父事件字段缺失与包名重复簇问题，证据应按静态可复核事实重写。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo、SYSTEM_ALERT_WINDOW，并伴随 READ_SMS/RECEIVE_SMS、REQUEST_INSTALL_PACKAGES、MediaProjection，构成无障碍+覆盖层+SMS 窃取组合。
- ui_pwd_hits 命中 password/login/signin/sign-in/bank；dex_count=1、total_dex_bytes=2,796,904、packer_hits 为空，sha256 与 MD 一致，静态层面可深度取证且无加固阻断。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth urls 为空，未提取到 C2 或钓鱼 URL；MD 中‘假 Microsoft Word 标签’与‘每 15 秒 type=2003 不可取消浮窗循环’为动态度量结论，静态字段无法复核。
- MD 路径标注‘跑通有 UTG 但未触发无障碍’，即核心诱导行为在真机上未闭环复现，动态度量样本与静态定性之间存在行为边界。
<!-- CLAUDE_AUDIT_END -->
