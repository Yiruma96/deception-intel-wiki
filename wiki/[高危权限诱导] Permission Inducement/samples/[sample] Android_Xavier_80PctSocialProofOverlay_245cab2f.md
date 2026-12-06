---
title: "[sample] Android_Xavier_80PctSocialProofOverlay_245cab2f（Xavier清理木马Master Cleanner：90%黑底图文遮罩+从众话术80%用户已开启诱导全窗口监控）"
category: 高危权限诱导
platform: Android
family: Xavier
sha256: 245cab2f38c539c9daec89c9d00394b8699da18641af872b8f9cbe57a48a9e18
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Xavier__245cab2f38.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Xavier__245cab2f38"
source_pool: Pool02_UTG_NoA11y
package_name: "com.appativesh.masterclean"
year: 2017
target_sdk: 22
permission_count: 28
attack_surface:
  - android_90pct_black_settings_overlay_guide
coercion_mechanisms:
  - social_proof_80_percent_users_enabled_lure
  - no_info_collection_false_assurance
evasion_techniques:
  - misspelled_brand_master_cleanner
  - narrowed_description_vs_canretrievewindowcontent
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_Xavier_80PctSocialProofOverlay_245cab2f（Xavier清理木马Master Cleanner：90%黑底图文遮罩+从众话术80%用户已开启诱导全窗口监控）

> **一句话画像**：28 权限 `Xavier` 系清理木马 `Master Cleanner`（越南签名 `O=appative, C=VN`）：多业务页反复触发跳转系统无障碍并瞬间压上 **90% 黑底两步图文遮罩**，采用典型社会心理学从众话术（**“80% 用户已开启” + “绝不收集任何信息”**）软化警惕，实则开启 `canRetrieveWindowContent=true` 与 `WindowManager` 全局叠窗。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `245cab2f38c539c9daec89c9d00394b8699da18641af872b8f9cbe57a48a9e18` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Xavier` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.appativesh.masterclean` / `2017` / `SDK 22` / `28 项` |
| 桌面显示名 / 无障碍列表服务名 | `Master Cleanner` / `Master Cleanner` |
| 签名证书主题（APK 深度解析） | `Common Name: appative, Organization: appative, Country: VN` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `8,699,854` 字节 |
| 本地 APK 实体路径 | [Xavier__245cab2f38.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__245cab2f38.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Xavier__245cab2f38.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Xavier__245cab2f38/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Xavier__245cab2f38`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **社会从众心理话术（Social Proof）实证**：丰富了“恐吓/故障”之外的软性劝诱比例统计维度，展示 `3B-Agent` 对跨风格诱导话术的覆盖力。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：品牌名拼写异常（Cleanner 而非 Cleaner）；无障碍用途声明窄化（只说'停止不必要的应用/不收集信息'），而服务实际声明 canRetrieveWindowContent=true、监听 typeWindowStateChanged，并在类内持有 WindowManager + MyDesktopLayout 悬浮窗与 BroadcastReceiver；Acc
- **核心申请链摘要**：清理工具在进程管理页点击后先跳系统无障碍列表、再立刻压上 90% 黑底半透明图示遮罩，用两张步骤图教学开启 Master Cleanner 无障碍服务，并以'不收集任何信息''80% 用户已开启'话术降低戒心，多个业务页会反复拉起同一引导。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_90pct_black_settings_overlay_guide`
  - 诱导/胁迫机制：`social_proof_80_percent_users_enabled_lure, no_info_collection_false_assurance`
  - 规避与对抗特征：`misspelled_brand_master_cleanner, narrowed_description_vs_canretrievewindowcontent`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
