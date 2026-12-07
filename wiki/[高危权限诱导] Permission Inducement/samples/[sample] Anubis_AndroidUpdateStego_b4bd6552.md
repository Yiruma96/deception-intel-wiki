---
title: "[sample] Anubis_AndroidUpdateStego_b4bd6552（2024真机UTG：伪装Android Update+隐写image/mediumcrop反射解密二阶段DEX）"
category: 高危权限诱导
platform: Android
family: Anubis
sha256: b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd
first_seen: 2024
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Anubis__b4bd65520d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__b4bd65520d"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Anubis]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Anubis_AndroidUpdateStego_b4bd6552（2024真机UTG：伪装Android Update+隐写image/mediumcrop反射解密二阶段DEX）

> **一句话核心结论**：2024 年真机 UTG 实测 Anubis 样本（`Android Update`），冷启动即由 `Application` 解密伪装图片资源 `image/mediumcrop` 反射加载二阶段 DEX，在无障碍列表中伪称 `Active Secure Service` 且零用途说明，强阻断诱权。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd` |
| 威胁家族 / 平台 / 年份 | **Anubis** / Android / `2024` |
| 包名 / 桌面显示名 | `com.kcyhit.tjdedz` / `Android Update` |
| 宣称伪装品牌 | 伪装为系统「Android 更新」组件；无障碍服务对外宣称「Active Secure Service」（安全服务），settingsActivity 仍残留模板值 com.example.root.myapplication.MainActivity |
| 系统无障碍列表服务名 | `Active Secure Service` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层]] |
| 本地 APK 实体路径 | [Anubis__b4bd65520d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__b4bd65520d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__b4bd65520d.apk`, `370,274` 字节) |
| 本地真机 UTG 实测目录 | [Anubis__b4bd65520d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__b4bd65520d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__b4bd65520d`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：启动即由 Application 解密 image/mediumcrop 并反射加载二阶段 DEX，无障碍服务与全部引导页面均在加密载荷内运行期构建，明文包内仅留伪装名 Android Update 与无说明的 Active Secure Service。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：显示名为系统更新（Android Update）却无任何更新功能，包名 com.kcyhit.tjdedz 与真实 Application 类 com.hatsdi.tiscpme.rkAOtE 不一致；无障碍配置 android:description 完全缺失（系统列表无用途说明）；settingsActivity 指向不存在的 com.example.root.myapplication
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：包名 `com.kcyhit.tjdedz` 与真实 `Application` 类 `com.hatsdi.tiscpme.rkAOtE` 异源且残留黑产模板 `settingsActivity=com.example.root.myapplication`，呈现高度模板化的工业生成特征。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_android_system_update_lure`, `fake_active_secure_service_a11y_name`, `cold_start_and_background_relaunch`
- **对抗规避手法（`evasion_techniques`）**：`image_stego_mediumcrop_dex_decrypt`, `missing_a11y_description`, `multi_alias_camouflage`, `residual_template_settings_activity`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 357,348 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__b4bd65520d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 357,348 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 357,348 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
