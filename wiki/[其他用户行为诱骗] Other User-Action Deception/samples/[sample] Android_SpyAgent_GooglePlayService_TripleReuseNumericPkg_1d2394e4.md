---
title: "[sample] Android_SpyAgent_GooglePlayService_TripleReuseNumericPkg_1d2394e4（SpyAgent静默键录木马Google Play Service：应用名/服务名/描述三重复用仿冒+数字英文包名混淆+冷启动隐标静默读屏）"
category: 密码框诱导
platform: Android
family: SpyAgent
sha256: 1d2394e4501d1ed83259333e5aa81cdbc58557c42a4d4976982d84dd6fdd4128
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyAgent__1d2394e450.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyAgent__1d2394e450"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android_accessibility_abuse", "sms_contacts_harvesting"]
coercion_mechanisms: ["google_play_service_impersonation", "accessibility_service_lure"]
evasion_techniques: ["hardcoded_private_ip_c2", "external_payload_download"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_SpyAgent_GooglePlayService_TripleReuseNumericPkg_1d2394e4（SpyAgent静默键录木马Google Play Service：应用名/服务名/描述三重复用仿冒+数字英文包名混淆+冷启动隐标静默读屏）

> **一句话画像**：`SpyAgent` 静默凭据窃取实样（`com.system.android.updater`，21 项权限，简易自签证书 `CN=hellow`）：将 `android:label`、无障碍服务 `label` 与无障碍 `description` **三处全部复用为 `@string/app_name="Google Play Service"`**，内部代码包采用 `nine.ninere`、`ten`、`eleven`、`thirteen` 英文数字混淆，冷启动零弹窗直接隐藏桌面图标，后台静默借无障碍采集所有应用窗口中的账密与输入文本。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1d2394e4501d1ed83259333e5aa81cdbc58557c42a4d4976982d84dd6fdd4128` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `SpyAgent` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2018` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.system.android.updater` / `Google Play Service` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `21` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: hellow` |
| DEX 高危原语命中 | `a11y_find_by_text` |
| 本地 APK 实体路径 | [SpyAgent__1d2394e450.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__1d2394e450.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyAgent__1d2394e450.apk`) |
| 本地 UTG/静态审计目录 | [SpyAgent__1d2394e450](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyAgent__1d2394e450) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyAgent__1d2394e450/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **三重 `Google Play Service` 品牌占位 + 系统风格包名**：外层包名 `com.system.android.updater` 冒充系统更新器，三个面向用户的展示槽位统一冒充 Google Play Service，专门配合外部客服/诱骗链让受害者误认其为官方核心组件而手动开启。
- **极简无前景 UI 间谍范式**：静态无任何诱导页面，证明 `SG` 头部系统服务签名校验是防御零前台 UI 静默间谍的第一道硬闸门。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_passive_keylogger, google_play_service_impersonation`
  - 诱导/胁迫机制：`triple_identity_reuse_google_play_service, post_launch_icon_disappearance`
  - 规避与对抗特征：`numeric_word_package_obfuscation_nine_ten_eleven, zero_in_app_guidance_external_social_engineering, self_signed_cn_hellow_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断非 Google 官方签名（`CN=hellow`）却同时冒用 `com.system.android.updater` 包名与 `Google Play Service` 三重标签的仿冒应用。
  - **HSDR（高敏行为识别）**：拦截冷启动立即隐藏桌面图标且由无障碍服务跨全应用读取输入框内容的静默键录行为。
  - **3B-Agent**：在系统无障碍列表揭穿伪 `Google Play Service` 的真实非官方证书来源。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 APK 含可作静态标识检测的对象：应用名/无障碍服务名/描述三处复用仿冒“Google Play Service”并声明无障碍服务，满足 SG 静态标识层识别条件。
- **落盘二进制精确校验**：`SHA-256 = 1d2394e4501d1ed83259333e5aa81cdbc58557c42a4d4976982d84dd6fdd4128` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__1d2394e450.apk)

**实证复核摘要**：该样本为单个 dex、约 2.16MB 未加壳的 Android 间谍软件：经无障碍服务静默读屏，并密集收集短信、联系人、通话记录，向硬编码私网 IP 回传，另设 Google Drive 外部载荷下发点；静态字节层证据自洽。因无任何 UI 假密码框/覆盖层证据，不应按“密码框诱导”计入，应改判为静默窃密子轨；动态行为与具体回传内容未在静态边界内确认。

**本地磁盘实测证据锚点**：
- 清单声明 BIND_ACCESSIBILITY_SERVICE 并命中 AccessibilityService/AccessibilityNodeInfo，同时申请 READ_SMS、RECEIVE_SMS、SEND_SMS、READ_CONTACTS、WRITE_SETTINGS 等 21 项权限，具备无障碍读屏与短信/联系人窃取能力。
- 内置硬编码回传地址 hxxp://192[.]168[.]1[.]23:46/hello/upload 与载荷下载 hxxps://drive[.]google[.]com/uc?export=download&id=0B7XnkW5Cp2z4YTVRTnR2M3lIQ2M；dex 总量 2,159,728 字节、单 classes.dex、packer_hits 为空。

**自查纠偏记录（较旧版报告修正项）**：
- 目录归入[密码框诱导]，但 CRED_NO_OVERLAY 标记成立、ui_pwd_hits 仅为 'password'/'login' 字符串命中，无假密码弹窗或覆盖层证据，实为无 UI 的无障碍静默窃密木马，应改判子轨
- 存在 DUP_PKG_CLUSTER 与 E8-PLATFORM-NONSTANDARD：Android APK 被置于 Web 语义的凭据钓鱼类目下
<!-- CLAUDE_AUDIT_END -->
