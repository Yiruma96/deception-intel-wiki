---
title: "[sample] APT_SpyC23_PUA_UFFF8_OEMAutostart_7d3a00c9（APT-C-23 SpyC23：7动态变脸图标+私用区字符U+FFF8隐名+小米华为荣耀自启+Privacy Center无障碍）"
category: APT攻击
platform: Android
family: SpyC23
sha256: 7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa
first_seen: 2020
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyC23__7d3a00c93c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyC23__7d3a00c93c"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, APT攻击, SpyC23]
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
# [sample] APT_SpyC23_PUA_UFFF8_OEMAutostart_7d3a00c9（APT-C-23 SpyC23：7动态变脸图标+私用区字符U+FFF8隐名+小米华为荣耀自启+Privacy Center无障碍）

> **一句话核心结论**：中东 **APT-C-23（Arid Viper）SpyC23** 实测样本（`com.telegram.safe`），伪装 `Telegram` / `Google Play services for Edge`，内置 7 个随机切换系统图标别名（Wi-Fi/Bixby/设置/透明等）、采用私用区字符 **`U+FFF8`** 制造隐名，并以 5 个不可取消弹窗配小米/华为/荣耀自启页强推开启名为 `Privacy Center` 的无障碍服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa` |
| 威胁家族 / 平台 / 年份 | **SpyC23** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `com.telegram.safe` / `Google Play services for Edge（启用中的 launcher 别名为 Telegram，图标为 Telegram 图标）` |
| 宣称伪装品牌 | 冒充 Google Play services（系统组件）与 Telegram（聊天应用）双重身份 |
| 系统无障碍列表服务名 | `Privacy Center` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号]] |
| 本地 APK 实体路径 | [SpyC23__7d3a00c93c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__7d3a00c93c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__7d3a00c93c.apk`, `27,244,668` 字节) |
| 本地真机 UTG 实测目录 | [SpyC23__7d3a00c93c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyC23__7d3a00c93c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyC23__7d3a00c93c`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以 Google Play services for Edge / Telegram 双重伪装，用 5 个不可取消的原生弹窗以'聊天加密/私聊/视频通话/通知'为借口反复索权，配合应用详情页与小米/华为/荣耀自启页跳转，把用户推向名为 Privacy Center 的全局无障碍服务，并在返回设置页时续弹形成循环。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 7 个 activity-alias 共用 Main，按 RANDOM_ICON/ICON_CHANGED 配置随机切换 Wi-Fi/Chrome/Play Services/Bixby/设置/透明/Telegram 图标与名称；2) sys_name 使用私用区字符 U+FFF8 造成'空白名称'挤出告警；3) 小米跳转时 package_label 伪造成 Dev
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：同时涵盖国产主流 OEM（华为/荣耀/小米）后台自启页定向适配与 Unicode 特殊区字符 `U+FFF8` 隐名，对华为端侧防护策略具有极直接的参考价值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_oem_autostart_abuse`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`five_non_cancelable_chat_encryption_dialogs`, `xiaomi_huawei_honor_autostart_deep_links`, `privacy_center_a11y_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`seven_random_icon_aliases_wifi_bixby_settings`, `unicode_pua_ufff8_invisible_name`, `dual_google_edge_and_telegram_masquerade`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 3,569,596 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__7d3a00c93c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 3,569,596 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 3,569,596 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
