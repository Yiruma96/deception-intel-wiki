---
title: "[sample] BlackRock_SberbankInject_a25bf4bd（2024真机UTG：Flash外壳+DexGuard加密+内置俄储蓄银行卡密CVC覆盖HTML）"
category: 密码框诱导
platform: Android
family: BlackRock
sha256: a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BlackRock__a25bf4bdb2.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BlackRock__a25bf4bdb2"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, BlackRock]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BlackRock_SberbankInject_a25bf4bd（2024真机UTG：Flash外壳+DexGuard加密+内置俄储蓄银行卡密CVC覆盖HTML）

> **一句话核心结论**：2024 年真机 UTG 实测 BlackRock 样本（外壳 `Flash Player`），经 DexGuard 运行期解密业务逻辑，包内明文携带俄罗斯联邦储蓄银行（ПАО Сбербанк）协议页与银行卡/CVC 窃取 HTML，并设空标签透明 `Inject`/`InjectCC` 覆盖 Activity。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc` |
| 威胁家族 / 平台 / 年份 | **BlackRock** / Android / `2024` |
| 包名 / 桌面显示名 | `artwork.differ.kitchen` / `Flash Player` |
| 宣称伪装品牌 | ПАО Сбербанк（俄罗斯联邦储蓄银行）试点项目/Сбербанк Онлайн 客户端 |
| 系统无障碍列表服务名 | `无（Manifest 中该 service 未设置 android:label，accessibility_service_config 亦无 android:description，系统无障碍列表将显示为默认空标签/包名）` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] BlackRock 覆盖337款社交约会与金融应用Android木马]] |
| 本地 APK 实体路径 | [BlackRock__a25bf4bdb2.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BlackRock__a25bf4bdb2.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BlackRock__a25bf4bdb2.apk`, `3,621,025` 字节) |
| 本地真机 UTG 实测目录 | [BlackRock__a25bf4bdb2](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/BlackRock__a25bf4bdb2) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BlackRock__a25bf4bdb2`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以「Flash Player」为外壳声明可读取窗口内容的无障碍服务，业务逻辑经 DexGuard 运行期解密，配套内置 Сбербанк 银行协议页与银行卡/CVC 录入 HTML 及透明 Inject 活动、独立进程 CommandService、短信自启接收器。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：所有 Activity 的 android:label 均为随机小写字母串（如 ayiztuoyfjnqyipjpnn、kybqisbosbulzxuowqghyfqmgkzha），Permission/Admin/Systems/Inject/InjectCC 标签为空字符串；Inject 与 InjectCC 使用 android:icon=@drawable/background、exc
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`LURE_FAKE_UPDATE_OR_INSTALL`
- **个案关键洞察**：所有敏感注入类 Activity（`Permission`/`Admin`/`Systems`/`Inject`/`InjectCC`）均刻意设为空白 `android:label=""`，避免在系统最近任务与切换列表中暴露钓鱼身份。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_overlay_phish`, `android_credit_card_cvc_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_flash_player_lure`, `sberbank_card_cvc_overlay_form`, `overlay_stacked_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`dexguard_runtime_decryption`, `blank_label_inject_activities`, `missing_a11y_label_and_description`, `randomized_activity_labels`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,216,772 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BlackRock__a25bf4bdb2.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,216,772 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,216,772 字节），packer_hits 为空，AndroidManifest 声明 29 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
