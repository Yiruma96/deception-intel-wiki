---
title: "[sample] Android_Helper_176PermRecordHigh_CNEuphemism_a860621c（全库最高176权限样本Helper/firewey：中文资源将无障碍漂白为开启辅助权限+CleanMaster探测服务伪装）"
category: 高危权限诱导
platform: Android
family: Helper-Cleaner
sha256: a860621ca11cd660118a4127c12e91b64f3dca7caea137b2a15b39001184b203
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Helper__a860621ca1.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Helper__a860621ca1"
source_pool: Pool02_UTG_NoA11y
package_name: "com.mufc.fireymn"
year: 2020
target_sdk: 21
permission_count: 176
attack_surface:
  - android_extreme_176perm_cleaner_a11y
  - android_chinese_euphemism_a11y_lure
coercion_mechanisms:
  - clean_master_lag_fix_privacy_guarantee_lure
  - system_description_tap_top_right_switch_guide
evasion_techniques:
  - 176_manifest_permissions_corpus_record_high
  - chinese_euphemism_fuzhu_quanxian_replacing_wuzhangai
  - transparent_no_ui_launch_and_encrypted_module
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_Helper_176PermRecordHigh_CNEuphemism_a860621c（全库最高176权限样本Helper/firewey：中文资源将无障碍漂白为开启辅助权限+CleanMaster探测服务伪装）

> **一句话画像**：创下全库最高权限数纪录的 **176 项权限** `Helper` 实样（`com.mufc.fireymn` / `firewey`，`Android Debug` 签名）：以透明无界面入口加载加密模块下发“清理卡慢应用、绝不收集个人数据”弹窗，并在中文资源中刻意把敏感词“无障碍”弱化改写为 **`开启辅助权限`**，服务类名则伪装为良性探测名 `cleanmaster.AccessibilityDetectService`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `a860621ca11cd660118a4127c12e91b64f3dca7caea137b2a15b39001184b203` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Helper-Cleaner` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.mufc.fireymn` / `2020` / `SDK 21` / `176 项` |
| 桌面显示名 / 无障碍列表服务名 | `firewey` / `firewey（无障碍服务 android:label=@string/app_name，与桌面名一致）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `2,057,931` 字节 |
| 本地 APK 实体路径 | [Helper__a860621ca1.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Helper__a860621ca1.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Helper__a860621ca1.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Helper__a860621ca1/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Helper__a860621ca1`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **中文话术委婉漂白（无障碍 → 辅助权限）实证**：对国内端侧反诈与企业安全场景极具参考价值，`3B-Agent` 语义层必须覆盖“辅助权限/便捷服务/智能协助”等同义替代诱导词。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务名在中文资源中被改写为「开启辅助权限」（sa__permission_open_accessibility）以弱化「无障碍」敏感词；服务类名伪装为 cleanmaster.AccessibilityDetectService（探测/检测语义）；实际承载逻辑的模块入口名为 ModuleConstants.AccessibilityDetectService=10 索
- **核心申请链摘要**：以透明无界面 Activity 静默启动，通过加密模块下发原生权限引导弹窗，把「无障碍服务」包装成清理后台卡慢应用并直接在系统无障碍说明里教用户点右上角开关，同时声明不收集任何个人数据。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_PRIVACY_GUARANTEE_CLAIM, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, COERCE_NO_SKIP_NON_CANCELABLE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_extreme_176perm_cleaner_a11y, android_chinese_euphemism_a11y_lure`
  - 诱导/胁迫机制：`clean_master_lag_fix_privacy_guarantee_lure, system_description_tap_top_right_switch_guide`
  - 规避与对抗特征：`176_manifest_permissions_corpus_record_high, chinese_euphemism_fuzhu_quanxian_replacing_wuzhangai, transparent_no_ui_launch_and_encrypted_module`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
