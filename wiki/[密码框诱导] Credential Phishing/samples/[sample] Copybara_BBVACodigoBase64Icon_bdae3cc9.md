---
title: "[sample] Copybara_BBVACodigoBase64Icon_bdae3cc9（2025真机UTG池02：假BBVA Codigo运行期注入Base64应用图标+5秒振动通知催权）"
category: 密码框诱导
platform: Android
family: Copybara
sha256: bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613
first_seen: 2025
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Copybara__bdae3cc96a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__bdae3cc96a"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, Copybara]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Copybara_BBVACodigoBase64Icon_bdae3cc9（2025真机UTG池02：假BBVA Codigo运行期注入Base64应用图标+5秒振动通知催权）

> **一句话核心结论**：2025 年 Pool-02 实测西班牙银行令牌 **Copybara** 样本（`BBVA Codigo`），HTML 源码藏有 `Chrome Update` 占位符与 `appiconhere` 插槽，运行期动态替换为 `BBVA Codigo` 及 Base64 图标，以西语“系统病毒防护”掩饰全权无障碍并每 5 秒振动通知强拉设置页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613` |
| 威胁家族 / 平台 / 年份 | **Copybara** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.ebhgqwi.qzgbqzm` / `BBVA Codigo` |
| 宣称伪装品牌 | Google Chrome（页面标题 “Chrome Update / Update your Google Chrome”），同时冒充 BBVA 银行品牌名，无障碍说明自称系统病毒防护 |
| 系统无障碍列表服务名 | `BBVA Codigo（服务 android:label 与 android:description 分别为 BBVA Codigo 与西语“允许系统保护您的设备，用无障碍事件查杀病毒”）` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |
| 本地 APK 实体路径 | [Copybara__bdae3cc96a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__bdae3cc96a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__bdae3cc96a.apk`, `12,130,184` 字节) |
| 本地真机 UTG 实测目录 | [Copybara__bdae3cc96a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__bdae3cc96a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__bdae3cc96a`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冷启动即用本地多语言 HTML 冒充“Chrome 更新”，把品牌字样替换为自身 BBVA Codigo 标识，三步图文教用户到无障碍列表打开同名开关，点击即跳 ACCESSIBILITY_SETTINGS，未授权则 5 秒节流反复弹振动通知并循环重跳。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：HTML 内以 'Chrome Update'/'Google Chrome' 占位符，运行时被 replace 为应用自身 label，并注入自身图标 base64 到 appiconhere；无障碍说明文案与真实能力（typeAllMask 全量读屏 + canPerformGestures 手势 + flagRetrieveInteractiveWindows）完全不
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：“动态 Base64 图标注入（`appiconhere`）”使同一份钓鱼 HTML 可无缝伪装成任何一家银行 App 自己的内置引导页。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_local_guide`, `android_banking_vnc_takeover`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`runtime_base64_icon_and_brand_html_swap`, `5s_throttled_vibration_notif_relaunch_loop`, `spanish_system_antivirus_a11y_description`
- **对抗规避手法（`evasion_techniques`）**：`appiconhere_base64_dynamic_injection`, `chrome_update_placeholder_masking`, `anti_sandbox_no_utg_trigger`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 15,270,168 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__bdae3cc96a.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 15,270,168 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 15,270,168 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 12 份。
<!-- CLAUDE_AUDIT_END -->
