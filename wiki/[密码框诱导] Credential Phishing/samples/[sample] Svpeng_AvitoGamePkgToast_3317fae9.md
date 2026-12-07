---
title: "[sample] Svpeng_AvitoGamePkgToast_3317fae9（真机UTG：劫持游戏包名冒充Avito+10秒俄语Toast指开Google Play无障碍死循环）"
category: 密码框诱导
platform: Android
family: Svpeng
sha256: 3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab
first_seen: 2019
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Svpeng__3317fae9ed.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Svpeng__3317fae9ed"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Svpeng]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Svpeng_AvitoGamePkgToast_3317fae9（真机UTG：劫持游戏包名冒充Avito+10秒俄语Toast指开Google Play无障碍死循环）

> **一句话核心结论**：真机 UTG 实测 Svpeng 样本，包名劫持手游 `com.nanohead.fort.last.world.war.bestActionGame`，桌面显示俄语 `Авито`，全程零自制引导页、仅抛一条 10 秒俄语 Toast 即直跳系统设置页诱开冒名为 `Google Play` 的服务并在 `onActivityResult` 无限重跳。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab` |
| 威胁家族 / 平台 / 年份 | **Svpeng** / Android / `2019` |
| 包名 / 桌面显示名 | `com.nanohead.fort.last.world.war.bestActionGame` / `Авито` |
| 宣称伪装品牌 | Google Play（在 Toast 中要求用户到无障碍菜单里找到名为「Google Play」的项并开启，实为自身 com.dubocf.skyrusher.vbutkamd9xn 服务） |
| 系统无障碍列表服务名 | `Google Play` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏]] |
| 本地 APK 实体路径 | [Svpeng__3317fae9ed.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Svpeng__3317fae9ed.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Svpeng__3317fae9ed.apk`, `270,294` 字节) |
| 本地真机 UTG 实测目录 | [Svpeng__3317fae9ed](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Svpeng__3317fae9ed) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Svpeng__3317fae9ed`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：无任何引导页面或教学图文，仅用一条冒充「Google Play」的俄语 10 秒 Toast 说明后直接跳转系统无障碍列表，并在 onActivityResult 检测未启用时无限重跳，形成不可取消的强制开启回路
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务显示名硬编码为 Google Play 以冒充官方商店；无障碍配置缺失 android:description，系统列表中不展示任何用途说明；accessibility-service 配置残留模板值 settingsActivity="com.example.root.myapplication.MainActivity"；类名/包名高度伪装（com.google.android.
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：“无任何自有引导页面、纯靠 10 秒系统 Toast + onActivityResult 死循环”证明端侧不能仅依赖扫描应用内 WebView/Dialog 页面，必须在 `HSDR` 捕获短时高频循环跳转系统设置行为。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`zero_ui_10s_toast_settings_jump`, `onactivityresult_infinite_relaunch_loop`
- **对抗规避手法（`evasion_techniques`）**：`hijacked_game_package_name`, `google_play_a11y_service_impersonation`, `missing_a11y_description`, `residual_template_settings_activity`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 533,620 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Svpeng__3317fae9ed.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 533,620 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 533,620 字节），packer_hits 为空，AndroidManifest 声明 19 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
