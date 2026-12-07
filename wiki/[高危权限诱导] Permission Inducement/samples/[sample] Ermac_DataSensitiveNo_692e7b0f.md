---
title: "[sample] Ermac_DataSensitiveNo_692e7b0f（2024真机UTG：双重伪造isAccessibilityTool=true与accessibilityDataSensitive=no抹除受限警告）"
category: 高危权限诱导
platform: Android
family: Ermac
sha256: 692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd
first_seen: 2024
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ermac__692e7b0f65.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__692e7b0f65"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Ermac]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Ermac_DataSensitiveNo_692e7b0f（2024真机UTG：双重伪造isAccessibilityTool=true与accessibilityDataSensitive=no抹除受限警告）

> **一句话核心结论**：2024 年真机 UTG 实测 Ermac 样本（`HookAPP`），在无障碍配置中**同步伪造 `android:isAccessibilityTool="true"` 与 `accessibilityDataSensitive="no"`** 试图双重抹除 Android 13–14 系统“可查看敏感数据”警示，叠加远端 HTML 悬浮引导与 2s/3s `PendingIntent` 死循环。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd` |
| 威胁家族 / 平台 / 年份 | **Ermac** / Android / `2024` |
| 包名 / 桌面显示名 | `com.nisarexubunajo.xaroca` / `HookAPP` |
| 宣称伪装品牌 | Chrome Update Service（Chrome 更新服务）；另有 Facebook / Google Play / Gmail / Contacts / WhatsApp / Youtube / Chrome / Instagram / TikTok / Telegram 共 12 个 activity-alias 备用伪装身份 |
| 系统无障碍列表服务名 | `HookAPPService` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]] |
| 本地 APK 实体路径 | [Ermac__692e7b0f65.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__692e7b0f65.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__692e7b0f65.apk`, `1,501,631` 字节) |
| 本地真机 UTG 实测目录 | [Ermac__692e7b0f65](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__692e7b0f65) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__692e7b0f65`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即用 WindowManager 全屏/底部悬浮 WebView 把远端 HTML 渲染成伪『Chrome Update Service』启用提示，同时跳系统无障碍设置页并以 2s/3s 定时器和 PendingIntent 自拉起循环重跳，服务侧用 isAccessibilityTool=true 抹掉受限警告
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务声明 android:isAccessibilityTool="true" 且 accessibilityDataSensitive="no"，使系统无障碍列表不展示『可查看屏幕内容/敏感数据』受限警告；2) 服务标签 HookAPPService 与页面宣称的 Chrome Update Service 完全无关，而真实应用名仅为 HookAPP；3) 12 个 activi
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_WEBVIEW_REMOTE_URL`、`LURE_FAKE_UPDATE_OR_INSTALL`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：重要 Android 14+ 协议级对抗实证：双属性伪造证明操作系统声明式属性绝不能作为端侧安全白名单依据。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_remote_guide`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_fullscreen_and_bottom_webview_overlay`, `pendingintent_2s_3s_self_relaunch`, `fake_chrome_update_service_lure`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `forged_accessibility_data_sensitive_no`, `multi_brand_activity_aliases`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,997,300 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__692e7b0f65.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,997,300 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,997,300 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS。
<!-- CLAUDE_AUDIT_END -->
