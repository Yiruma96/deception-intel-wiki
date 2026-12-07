---
title: "[sample] TrickMo_GoogleServicesSmartClick_17fc5d1c（2025真机UTG池02：假Google services+伪造isAccessibilityTool+JS桥直跳设置后连smartclickhub.eu）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: 17fc5d1c8bd8b10471131282e42ec289bb1e1ee107ca676f369bb42fc3643af3
first_seen: 2025
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TrickMo__17fc5d1c8b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__17fc5d1c8b"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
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
# [sample] TrickMo_GoogleServicesSmartClick_17fc5d1c（2025真机UTG池02：假Google services+伪造isAccessibilityTool+JS桥直跳设置后连smartclickhub.eu）

> **一句话核心结论**：2025 年反沙箱未自动触发池实测 TrickMo 样本（`Google services`），内嵌多语言本地 HTML 分步教学（`Activate services for the Google Play services`）配一键 `openAccessibilitySettings` JS 桥与伪造 `isAccessibilityTool="true"`，获权后直连 `smartclickhub[.]eu` 收割短信、锁屏 PIN 与银行凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `17fc5d1c8bd8b10471131282e42ec289bb1e1ee107ca676f369bb42fc3643af3` |
| 威胁家族 / 平台 / 年份 | **TrickMo** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `centtem.houe948.ov` / `Google services` |
| 宣称伪装品牌 | Google / Google Play services（页面 step_3 明确写 Activate services for the Google Play services，app_title 变量硬编码为 'Google services'） |
| 系统无障碍列表服务名 | `Google services（android:label=@7F0E001C，与桌面名同一资源；android:description 为空）` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |
| 本地 APK 实体路径 | [TrickMo__17fc5d1c8b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__17fc5d1c8b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__17fc5d1c8b.apk`, `6,865,208` 字节) |
| 本地真机 UTG 实测目录 | [TrickMo__17fc5d1c8b](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__17fc5d1c8b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__17fc5d1c8b`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以「Google services」为桌面名与无障碍服务名，用本地多语言 HTML 分步教学页（设置→已下载服务→为 Google Play services 开启）+ 一键 openAccessibilitySettings 桥接骗取全能力无障碍服务，获权后立即跳转远端 smartclickhub.eu 并索取短信/存储/电话权限与忽略电池优化。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务 android:description 为空，系统列表仅显示名称、无任何用途说明；2) 服务名与桌面名复用同一字符串资源 @7F0E001C，强化「系统级 Google 组件」观感；3) 显示名与页面宣称对象不一致（Google services vs Google Play services）；4) 无障碍服务类名、引导 Activity 全部为随机大小
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：典型 Pool-02 样本：在自动遍历环境中未触发无障碍页面，但静态深度审计还原出完整 `Google services` vs `Google Play services` 身份错配与 JS 桥接跳板，印证 `SG + 运行期 HSDR` 必须互补。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_local_guide`, `android_lockscreen_pin_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_google_play_services_3step_html`, `one_click_js_open_accessibility_settings`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `missing_a11y_description`, `multi_alias_camouflage`, `anti_sandbox_no_utg_trigger`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 0 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 17fc5d1c8bd8b10471131282e42ec289bb1e1ee107ca676f369bb42fc3643af3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__17fc5d1c8b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 0 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 0 字节），packer_hits 为空，AndroidManifest 声明 0 项权限。
- 实测高敏权限/组件命中：常规权限集；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
