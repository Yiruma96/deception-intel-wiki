---
title: "[sample] Android_BoostClicker_10PermNoLauncherCvzjem_c91327f7（BoostClicker 10权限无桌面入口壳ConfigAPKs：空描述AccService反射分派assets/cvzjem加密载荷）"
category: 高危权限诱导
platform: Android
family: BoostClicker
sha256: c91327f7e48ca64c829c29e6bcb30451dab6c9d32386048165702df3a728c173
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BoostClicker__c91327f7e4.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BoostClicker__c91327f7e4"
source_pool: Pool02_UTG_NoA11y
package_name: "com.xolo.qifyf"
year: 2020
target_sdk: 21
permission_count: 10
attack_surface:
  - android_iconless_main_no_launcher_dropper
  - android_reflective_a11y_event_dispatcher
coercion_mechanisms:
  - fake_system_configapks_hidden_loader
evasion_techniques:
  - only_10_perms_main_without_launcher_exclude_recents
  - empty_string_a11y_description_and_assets_cvzjem
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_BoostClicker_10PermNoLauncherCvzjem_c91327f7（BoostClicker 10权限无桌面入口壳ConfigAPKs：空描述AccService反射分派assets/cvzjem加密载荷）

> **一句话画像**：仅 **10 项权限**的极简空壳 `ConfigAPKs`（`com.xolo.qifyf`）：`AdTransActivity` 仅声明 `MAIN` 而剔除 `LAUNCHER` 且设 `excludeFromRecents` 实现无桌面图标潜伏，无障碍描述故意指向空字符串资源，收到事件即反射分派给加密资产 **`assets/cvzjem`** 动态下发后续点击与引导页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `c91327f7e48ca64c829c29e6bcb30451dab6c9d32386048165702df3a728c173` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `BoostClicker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.xolo.qifyf` / `2020` / `SDK 21` / `10 项` |
| 桌面显示名 / 无障碍列表服务名 | `ConfigAPKs` / `ConfigAPKs（android:label=@string/app_name，用途说明 android:description=@string/access_desc 为空字` |
| 签名证书主题（APK 深度解析） | `Common Name: com.xolo.qifyf` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `197,518` 字节 |
| 本地 APK 实体路径 | [BoostClicker__c91327f7e4.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BoostClicker__c91327f7e4.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BoostClicker__c91327f7e4.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BoostClicker__c91327f7e4/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BoostClicker__c91327f7e4`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **10 权限 + 空描述 + 无 LAUNCHER 反射分派壳**：进一步验证静态-动态协同对空壳型点击欺诈样本的检出路径。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 指向空字符串资源（系统列表中用途说明为空白，用户无法判断授权后果）；AdTransActivity 声明 android.intent.action.MAIN 但无 LAUNCHER category，桌面无图标且 excludeFromRecents，仅能被显式 Intent/广播拉起；两处 Activity 均为 Th
- **核心申请链摘要**：空壳壳包 ConfigAPKs 以空白说明的 AccService + 无图标隐藏入口 AdTransActivity 为壳，无障碍事件经反射分派给 assets/cvzjem 加密载荷，诱导流程与权限申请页面全部在运行期由外部载荷下发，静态层仅暴露门禁校验与开机自启拉前台。
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, ID_MULTI_ALIAS_CAMOUFLAGE, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, COERCE_OVERLAY_STACK_ON_SETTINGS`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_iconless_main_no_launcher_dropper, android_reflective_a11y_event_dispatcher`
  - 诱导/胁迫机制：`fake_system_configapks_hidden_loader`
  - 规避与对抗特征：`only_10_perms_main_without_launcher_exclude_recents, empty_string_a11y_description_and_assets_cvzjem`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
