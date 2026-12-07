---
title: "[sample] TrickMo_ClickerJsonAutoGrant_11af0da9（2024真机UTG池02：内置clicker.json自动点按配置+逐字抄袭Google描述+伪造isAccessibilityTool）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: 11af0da9a7c5f65bb098ed52973e814b12eba492fb3615a5fada5d4cc390928d
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TrickMo__11af0da9a7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__11af0da9a7"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, TrickMo]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] TrickMo_ClickerJsonAutoGrant_11af0da9（2024真机UTG池02：内置clicker.json自动点按配置+逐字抄袭Google描述+伪造isAccessibilityTool）

> **一句话核心结论**：2024 年 Pool-02 实测 **TrickMo** 样本（`consnews.matt960.can`，四处标签统一冒充 `Google services` 并逐字抄袭官方描述），冷启动播放假加载动画引流三步教学，内置规则文件 **`clicker.json`** 自动代点系统确认窗与设备管理器激活，随后跳转 `xxxtik[.]com`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `11af0da9a7c5f65bb098ed52973e814b12eba492fb3615a5fada5d4cc390928d` |
| 威胁家族 / 平台 / 年份 | **TrickMo** / Android / `2024` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `consnews.matt960.can` / `Google services` |
| 宣称伪装品牌 | Google Play services / Google services（Google LLC 官方服务） |
| 系统无障碍列表服务名 | `Google services` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |
| 本地 APK 实体路径 | [TrickMo__11af0da9a7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__11af0da9a7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__11af0da9a7.apk`, `8,950,126` 字节) |
| 本地真机 UTG 实测目录 | [TrickMo__11af0da9a7](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__11af0da9a7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__11af0da9a7`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冒充 Google services 的恶意样本，冷启动即用本地 HTML WebView 播放假加载动画后展示三步无障碍开启教学，点击按钮经 JS 桥跳系统无障碍设置，并配合 clicker.json 自动点按系统页完成授权/激活设备管理，获权后立即跳转 https://xxxtik.com 控制面板。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 consnews.matt960.can 与无障碍服务类名 mcomOWj1nw2rRdmt 均为随机无意义串；桌面名、入口 Activity 标签、无障碍服务名、WebView 页标题 app_title 全部统一为 'Google services'；android:description 逐字抄袭 Google Play 服务官方说明；accessibility
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`
- **个案关键洞察**：`clicker.json` 规则化自动点击引擎揭示 TrickMo 如何在授权瞬间毫秒级接管设备管理器与二次权限弹窗。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_lockscreen_pin_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_loading_animation_3step_html`, `clicker_json_automated_grant_and_devadmin`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `verbatim_plagiarized_google_a11y_description`, `quadruple_unified_google_services_labels`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,618,368 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 11af0da9a7c5f65bb098ed52973e814b12eba492fb3615a5fada5d4cc390928d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__11af0da9a7.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,618,368 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,618,368 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 11 份。
<!-- CLAUDE_AUDIT_END -->
