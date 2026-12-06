---
title: "[sample] Hook_GooglecomContacts_c5c5a99f（2024真机UTG：Googlecom伪装+Contacts无障碍名+2006悬浮层与PendingIntent自启）"
category: 密码框诱导
platform: Android
family: Hook
sha256: c5c5a99fb79efb383586ed7f7e16419dbb2b02a829aa0f976eadce9581edba44
first_seen: 2024
parent_event: "[[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__c5c5a99fb7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__c5c5a99fb7"
attack_surface: ["android_accessibility", "android_overlay", "android_webview_overlay_phish"]
coercion_mechanisms: ["cold_start_type2006_overlay", "pendingintent_2s_3s_self_relaunch", "turn_off_then_on_a11y_prompt"]
evasion_techniques: ["eleven_brand_activity_aliases", "contacts_system_app_a11y_label", "remote_base64_html_guide"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Hook]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Hook_GooglecomContacts_c5c5a99f（2024真机UTG：Googlecom伪装+Contacts无障碍名+2006悬浮层与PendingIntent自启）

> **一句话核心结论**：2024 年真机 UTG 实测 Hook 变体（桌面 `Googlecom`，11 个大厂动态别名），无障碍服务名冒充系统通讯录 `Contacts` 且描述诱导“若已开启请先关再开”，以 `type=2006` 悬浮窗加载远端 Base64 HTML 遮罩配合 `PendingIntent` 自启死循环逼权。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c5c5a99fb79efb383586ed7f7e16419dbb2b02a829aa0f976eadce9581edba44` |
| 威胁家族 / 平台 / 年份 | **Hook** / Android / `2024` |
| 包名 / 桌面显示名 | `com.sonirupiwebidoti.geyosego` / `Googlecom` |
| 宣称伪装品牌 | Google 系产品家族（Facebook、Google Play、Gmail、Contacts、WhatsApp、Youtube、Chrome、Instagram、TikTok、Telegram 共 10 个 activity-alias 与对应图标） |
| 系统无障碍列表服务名 | `Contacts` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 本地 APK 实体路径 | [Hook__c5c5a99fb7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__c5c5a99fb7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__c5c5a99fb7.apk`, `1,143,084` 字节) |
| 本地真机 UTG 实测目录 | [Hook__c5c5a99fb7](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__c5c5a99fb7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__c5c5a99fb7`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动空白页静默判定无障碍未开启后，用 type=2006 系统级悬浮窗 Activity 加载远端 Base64 HTML 引导页，再跳系统无障碍设置并叠加底部 WebView 遮罩，配合 2000/3000ms 定时器与 PendingIntent 自重启循环逼迫用户开启标名为 Contacts 的无障碍服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 11 个 activity-alias 共用同一 targetActivity 做图标/名称伪装，默认 enabled=false，运行期用 setComponentEnabledSetting 动态启停；2) 无障碍服务 label 设为 Contacts，description 写成『若已开启请先关再开』的刷新口吻以降低戒心；3) 引导页跑在 type=2006 系统悬浮窗中，不占用
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_WEBVIEW_LOCAL_HTML`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`LURE_DISMISS_SYSTEM_WARNING`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：采用 `PendingIntent` 定时自拉起替代简单 Handler，即使受害者尝试手动划掉任务卡片仍会被后台重新唤起，极大强化拒权阻断压迫感。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_type2006_overlay`, `pendingintent_2s_3s_self_relaunch`, `turn_off_then_on_a11y_prompt`
- **对抗规避手法（`evasion_techniques`）**：`eleven_brand_activity_aliases`, `contacts_system_app_a11y_label`, `remote_base64_html_guide`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
