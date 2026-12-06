---
title: "[sample] Sova_ChromeOEM3StepUpdate_bbaf483c（真机UTG池01：假Chrome更新成功+按机型定制三步无障碍教学+伪安全数据保护弹窗）"
category: 密码框诱导
platform: Android
family: Sova
sha256: bbaf483c2b6f67f22eb6e1fa00f200e9c1e201b0110070acaefd416cf846b1aa
first_seen: 2023
parent_event: "[[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__bbaf483c2b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__bbaf483c2b"
attack_surface: ["android_accessibility", "android_overlay", "android_cookie_and_credential_theft"]
coercion_mechanisms: ["fake_chrome_update_success_html", "oem_specific_3step_a11y_coaching", "fake_data_protection_security_dialog"]
evasion_techniques: ["plagiarized_accessibility_scan_desc", "repackaged_by_onliner_catalog_namespace", "encrypted_dex_payload"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 密码框诱导, Sova]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Sova_ChromeOEM3StepUpdate_bbaf483c（真机UTG池01：假Chrome更新成功+按机型定制三步无障碍教学+伪安全数据保护弹窗）

> **一句话核心结论**：真机 UTG 实测 Sova 样本（`com.crop.horse` / 内部 `by.onliner.catalog`，冒充 `Chrome`），冷启动以本地 HTML 伪称“浏览器更新成功”并按不同手机厂商定制三步教学，配合“开启无障碍保护数据”恐吓弹窗与盗用“扫描无障碍问题”描述诱权。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `bbaf483c2b6f67f22eb6e1fa00f200e9c1e201b0110070acaefd416cf846b1aa` |
| 威胁家族 / 平台 / 年份 | **Sova** / Android / `2023` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.crop.horse` / `Chrome` |
| 宣称伪装品牌 | Google Chrome（浏览器更新/无障碍服务） |
| 系统无障碍列表服务名 | `Chrome` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]] |
| 本地 APK 实体路径 | [Sova__bbaf483c2b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__bbaf483c2b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__bbaf483c2b.apk`, `4,962,211` 字节) |
| 本地真机 UTG 实测目录 | [Sova__bbaf483c2b](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Sova__bbaf483c2b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__bbaf483c2b`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冒名 Chrome 的恶意样本以本地 HTML WebView 假‘浏览器更新成功’+按机型定制的三步无障碍教学，配以‘开启无障碍才能保护数据’的假安全弹窗，把用户一步步引导到系统无障碍页开启名为 Chrome 的高权限服务，真正驱动跳转的代码藏于加密 DEX 载荷。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.crop.horse 与代码命名空间 by.onliner.catalog 冒充 Google Chrome；无障碍 description 使用通用‘scan your device for accessibility issues’话术掩盖 canRetrieveWindowContent/canPerformGestures/typeAllMask 高危
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：按 ROM 品牌分流定制三步教学页面，直接提升国产及海外异构机型上的受骗转化率。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_cookie_and_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_update_success_html`, `oem_specific_3step_a11y_coaching`, `fake_data_protection_security_dialog`
- **对抗规避手法（`evasion_techniques`）**：`plagiarized_accessibility_scan_desc`, `repackaged_by_onliner_catalog_namespace`, `encrypted_dex_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
