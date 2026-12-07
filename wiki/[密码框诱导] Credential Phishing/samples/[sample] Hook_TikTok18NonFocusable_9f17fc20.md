---
title: "[sample] Hook_TikTok18NonFocusable_9f17fc20（2024真机UTG：成人诱饵tiktok+18纯空白冷启动+不可聚焦WebView压栈无障碍页）"
category: 密码框诱导
platform: Android
family: Hook
sha256: 9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__9f17fc20c5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__9f17fc20c5"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Hook]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hook_TikTok18NonFocusable_9f17fc20（2024真机UTG：成人诱饵tiktok+18纯空白冷启动+不可聚焦WebView压栈无障碍页）

> **一句话核心结论**：2024 年真机 UTG 实测成人社工主题 Hook 样本（`tiktok+18`），纯空白界面直跳 `ACCESSIBILITY_SETTINGS` 并在系统设置页上方叠加不可聚焦（点击穿透）WebView 浮层配合 2 秒死循环逼权，内建 10 余款社交/Google 桌面图标别名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2` |
| 威胁家族 / 平台 / 年份 | **Hook** / Android / `2024` |
| 包名 / 桌面显示名 | `com.mugitepefaxade.ponowe` / `tiktok+18` |
| 宣称伪装品牌 | TikTok（短视频社交平台）+ 伪 Facebook / Google Play / Gmail / Contacts / WhatsApp / Youtube / Chrome / Instagram / Telegram 图标身份 |
| 系统无障碍列表服务名 | `tiktok+18` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 本地 APK 实体路径 | [Hook__9f17fc20c5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__9f17fc20c5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__9f17fc20c5.apk`, `2,934,067` 字节) |
| 本地真机 UTG 实测目录 | [Hook__9f17fc20c5](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__9f17fc20c5) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__9f17fc20c5`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以纯空白界面冷启动后直接跳转 ACCESSIBILITY_SETTINGS，并用 2 秒轮询 + onResume 重跳强制用户开启无障碍，同时在设置页上方叠加不可聚焦 WebView 悬浮遮罩做（本包为空的）指引，全程无取消入口与任何透明说明。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：十余个 activity-alias 复用同一 targetActivity com.mugitepefaxade.ponowe.zopulalekutu 并配 Facebook/Google Play/Gmail/Contacts/WhatsApp/Youtube/Chrome 等图标与名称，默认 enabled=false 可运行时启用换脸；真实包名 com.mugitepefaxade.
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：证实非金融主题（成人/短视频诱饵）同样是 Hook 银行覆盖木马的重要初始引流入口，不可仅盯金融类应用名做防御。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`adult_app_tiktok18_social_lure`, `blank_cold_start_direct_settings_jump`, `non_focusable_overlay_on_settings`, `2s_polling_relaunch_loop`
- **对抗规避手法（`evasion_techniques`）**：`ten_brand_activity_aliases`, `non_focusable_passthrough_webview_mask`, `zero_transparent_explanation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,789,920 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__9f17fc20c5.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,789,920 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,789,920 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
