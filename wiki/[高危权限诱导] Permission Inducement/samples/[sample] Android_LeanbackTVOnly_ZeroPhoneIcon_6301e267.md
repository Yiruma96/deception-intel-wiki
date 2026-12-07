---
title: "[sample] Android_LeanbackTVOnly_ZeroPhoneIcon_6301e267（System Update隐匿变体：仅注册Android TV LEANBACK_LAUNCHER实现手机桌面零图标+3秒电池白名单死循环）"
category: 高危权限诱导
platform: Android
family: SystemUpdate-LeanbackSpy
sha256: 6301e2673e7495ebdfd34fe51792e97c0ac01221a53219424973d851e7a2ac93
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SINGLETON_dd2c4abe20185af37b453aec__6301e2673e"
source_pool: Pool02_UTG_NoA11y
package_name: "com.update.system.important"
year: 2021
target_sdk: 21
permission_count: 34
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_LeanbackTVOnly_ZeroPhoneIcon_6301e267（System Update隐匿变体：仅注册Android TV LEANBACK_LAUNCHER实现手机桌面零图标+3秒电池白名单死循环）

> **一句话画像**：34 权限无桌面图标隐蔽间谍样本（`com.update.system.important` / `System Update`，泄露 AOSP 密钥）：常规主 Activity 完全不注册 `LAUNCHER` 类别，**仅在 `LeanbackLauncherActivity` 声明电视端 `LEANBACK_LAUNCHER`**，令普通手机安装后桌面零图标显示；同时以无描述 `Android Service` 潜伏并每 3 秒透明循环催开电池优化白名单。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `6301e2673e7495ebdfd34fe51792e97c0ac01221a53219424973d851e7a2ac93` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SystemUpdate-LeanbackSpy` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.update.system.important` / `2021` / `SDK 21` / `34 项` |
| 桌面显示名 / 无障碍列表服务名 | `System Update` / `Android Service` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `611,837` 字节 |
| 本地 APK 实体路径 | [SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SINGLETON_dd2c4abe20185af37b453aec__6301e2673e/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SINGLETON_dd2c4abe20185af37b453aec__6301e2673e`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **`LEANBACK_LAUNCHER` 跨形态隐匿图标实证**：规避静态检测“调用 `setComponentEnabledSetting` 隐藏图标”的传统规则，要求 `SG` 将“非 TV 应用却仅含 Leanback 入口 + 无障碍服务”列为高危结构特征。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签为泛化“Android Service”且完全缺失 android:description，系统授权页无法说明用途；MainActivity/Main2Activity 无 LAUNCHER 入口（仅 LeanbackLauncherActivity 带 LEANBACK_LAUNCHER），手机桌面不显示图标；三个 Activity 均为 Theme.Tra
- **核心申请链摘要**：该样本不做任何无障碍引导教学，只以无描述、名为“Android Service”的隐藏服务静默等待授权，同时用透明 Activity 每 3 秒循环跳转电池优化白名单并靠无障碍事件反复重拉主界面与服务来保活。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, LURE_FAKE_UPDATE_OR_INSTALL`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_leanback_only_iconless_persistence, android_3s_battery_whitelist_loop`
  - 诱导/胁迫机制：`3s_transparent_activity_battery_optimization_nag`
  - 规避与对抗特征：`leanback_launcher_only_zero_phone_desktop_icon, generic_android_service_empty_desc_a11y, leaked_aosp_test_key_34_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,106,148 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 6301e2673e7495ebdfd34fe51792e97c0ac01221a53219424973d851e7a2ac93` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,106,148 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,106,148 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
