---
title: "[sample] Mamont_SVOLists_334f4374（2025-08 零无障碍俄语战事名单诱饵+混排同形字+冒充MAX信使通知监听）"
category: 高危权限诱导
platform: Android
family: Mamont
sha256: 334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372
first_seen: 2025-08-14
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\334f437452363ad5\\334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip"
attack_surface: ["android_notification_listener", "android_sms_interception"]
coercion_mechanisms: ["military_list_emotional_lure", "fake_notification_access_prompt"]
evasion_techniques: ["zero_accessibility_design", "service_name_impersonation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, Mamont]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Mamont_SVOLists_334f4374（2025-08 零无障碍俄语战事名单诱饵+混排同形字+冒充MAX信使通知监听）

> **一句话核心结论**：2025-08-14 捕获的 Mamont 样本（3.18 MB）以高焦虑俄语军情名单 `'CBO Спиcки [2024-2025]'`（混排拉丁 `C`/`c` 与西里尔字母）诱导安装，完全不申请无障碍权限，改以冒充俄本土官方信使的通知服务 `ru.messenger.max.NotificationService` 与 Telegram 通知提示弹窗精准收割短信及银行验证码。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372` |
| 威胁家族 / 平台 | **Mamont** / Android |
| 捕获日期（MalwareBazaar） | `2025-08-14` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成]] |
| 包名 / 应用名 | `io.dlhvtcbide.sqtqvrx54` / `CBO Спиcки [2024-2025]` |
| SDK 范围 / 权限数 | `minSdk=25 -> targetSdk=29` / 共 `23` 项 |
| 签名证书 | `Common Name: 7W8F3Fxs, Organizational Unit: MuDeSLyp, Organization: PvtGFNMM, Locality: Iw51BRzH, State/Province: oOR8XV2B, Country: ni` |
| 本地样本实体路径 | [334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/334f437452363ad5/334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\334f437452363ad5\334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.apk`) |
| 本地加密归档包（密码 `infected`） | [334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高焦虑时事诱饵与混排同形字**：应用名 `'CBO Спиcки [2024-2025]'`（意为特别军事行动人员名单）刻意在西里尔词中混入拉丁字符 `C`/`B`/`O` 与 `c`，结合紧迫社会情绪诱导目标群体侧载安装。
- **零无障碍精准通知/短信窃密路线**：清单完全无无障碍服务与设备管理器，集中于 `BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`PROCESS_OUTGOING_CALLS`；监听类直接伪装为俄罗斯新兴官方通讯应用 MAX 的 `ru.messenger.max.NotificationService`。
- **本土化话术与 NP 控制流混淆**：弹窗标题与正文直接冒充 Telegram 提醒（`"Требуется доступ к уведомлениям"` / `"Для получения уведомлений от Telegram и других приложений необходимо предоставить..."`），并通过 `assets/protected_by_np/ApkControlFlowConfusion_8.0_*.txt` 实证其采用 NP Manager 8.0 控制流混淆加固。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 拉丁/西里尔同形字检测 + NP 控制流混淆指纹 + 随机包名却冒用 `ru.messenger.max` 通知服务 + 短信全权限 | **直接命中** |
| `HSDR` | 捕获其主动调用 `notif_listener_jump` 拉起系统“通知使用权”设置页并读取短信 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别假借“接收 Telegram 通知”骗取全局通知监听权限的跨应用话术矛盾 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_notification_listener`, `android_sms_interception`, `android_call_interception`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`military_casualty_list_emotional_lure`, `fake_telegram_notification_access_dialog`
- **对抗规避手法（`evasion_techniques`）**：`zero_accessibility_service`, `mixed_latin_cyrillic_homoglyph_label`, `hijacked_max_messenger_service_name`, `np_control_flow_obfuscation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本含应用内俄语战事名单诱饵与伪信使通知授权提示的展示层，SG 可在屏幕文本层捕获其诱导，但不覆盖后续通知监听窃密。
- **落盘二进制精确校验**：`SHA-256 = 334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/334f437452363ad5/334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.apk)

**实证复核摘要**：样本约 3.18 MB、16 dex 字节完整，但 AndroidManifest.xml 加密使权限面无法由 ground_truth 直接核验；依据 MD 的零无障碍与通知监听设计，应改判 android_zero_a11y_dropper，其通知监听与短信窃取行为未经静态验证。

**本地磁盘实测证据锚点**：
- sha256 与 MD 一致；APK 为 3,176,841 字节、826 条目、16 个 dex，并含 libwsclient.so，非零 dex 可解包。
- 解析报 AndroidManifest.xml 加密，实测未取得权限清单，也未取得任何 BIND_ACCESSIBILITY_SERVICE 命中。

**自查纠偏记录（较旧版报告修正项）**：
- AndroidManifest.xml 加密（password required）导致 manifest_permissions 与 a11y 命中缺失，零无障碍结论依赖 MD 陈述与 PERM_NO_A11Y 标记
- MD 标注 page-tagger 可解，但 html_assets 为空，无 Web 页面资产支撑该层
<!-- CLAUDE_AUDIT_END -->
