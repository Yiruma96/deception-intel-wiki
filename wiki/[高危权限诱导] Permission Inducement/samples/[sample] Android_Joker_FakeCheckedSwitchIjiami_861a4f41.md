---
title: "[sample] Android_Joker_FakeCheckedSwitchIjiami_861a4f41（Joker爱加密加壳桌面启动器：clickable=false假已开启Switch遮罩+残余iTouch隐私承诺+双HOME声明）"
category: 高危权限诱导
platform: Android
family: Joker
sha256: 861a4f41d6680f6021aa24d36d4be36961f134550a748b25bd75ca5db7d2f5e8
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Joker__861a4f41d6.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Joker__861a4f41d6"
source_pool: Pool03_StaticOnly
package_name: "com.windowspl.launcherwith"
year: 2021
target_sdk: 29
permission_count: 27
attack_surface:
  - android_fake_checked_switch_overlay
  - android_packed_launcher_a11y_hijack
coercion_mechanisms:
  - non_clickable_prechecked_switch_hand_gesture_guide
  - mismatched_itouch_no_data_collection_claim
evasion_techniques:
  - ijiami_commercial_packer_27_perms
  - secondary_home_launcher_intent_and_typo_ike
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_Joker_FakeCheckedSwitchIjiami_861a4f41（Joker爱加密加壳桌面启动器：clickable=false假已开启Switch遮罩+残余iTouch隐私承诺+双HOME声明）

> **一句话画像**：采用**爱加密商业壳**保护的 27 权限 `Joker` 系启动器实样（`com.windowspl.launcherwith` / `Smart Computer Style Launcher`）：在全屏半透明引导层绘制 `android:checked="true"` 且 `clickable="false"` 的**假已开启系统开关**配合手指图标误导点击，无障碍描述却穿帮自称 `iTouch` 并含拼错 `ike`，同时额外声明第二个 `HOME` 桌面入口。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `861a4f41d6680f6021aa24d36d4be36961f134550a748b25bd75ca5db7d2f5e8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Joker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.windowspl.launcherwith` / `2021` / `SDK 29` / `27 项` |
| 桌面显示名 / 无障碍列表服务名 | `Smart Computer Style Launcher` / `Smart Computer Style Launcher（服务 android:label 引用 @string/app_name；列表描述为 accessibility_ser` |
| 签名证书主题（APK 深度解析） | `Common Name: windowspl, Organizational Unit: windowspl, Organization: windowspl, Locality: windowspl, State/Province: windowspl, Country: 31` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `10,248,357` 字节 |
| 本地 APK 实体路径 | [Joker__861a4f41d6.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Joker__861a4f41d6.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Joker__861a4f41d6.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Joker__861a4f41d6/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Joker__861a4f41d6`) |
| 挂载主事件档案 | [[[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案]] |

## 2. 实际攻击手法与静态逆向实证

- **商业加固壳 + 假已开启 `Switch` 控件 + 穿帮模板品牌**：印证即使载荷经商业加壳保护，其引导层 XML 控件模式与说明文本冲突仍可被 `page-tagger + SG` 精准击穿。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍描述自称 iTouch 与显示名 Smart Computer Style Launcher 不一致；描述含拼写错误“ike”（应为 like），呈模板复用痕迹；引导层用 android:checked="true" 且 clickable="false" 的 Switch 伪装成“已开启”状态；另声明第二个 HOME 入口 FakeLauncherActivity（
- **核心申请链摘要**：以全屏半透明遮罩 + 不可点击假开关 + 指向手势手机构成高仿系统开关引导层，配合系统无障碍列表中以 iTouch 名义作出的“绝不收集个人信息”承诺，推动用户自行前往系统页开启高频监听通知的 MyAccService，真实跳转与获权后动作被爱加密壳隐藏。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_RESTRICTED_SETTINGS_COACHING, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_checked_switch_overlay, android_packed_launcher_a11y_hijack`
  - 诱导/胁迫机制：`non_clickable_prechecked_switch_hand_gesture_guide, mismatched_itouch_no_data_collection_claim`
  - 规避与对抗特征：`ijiami_commercial_packer_27_perms, secondary_home_launcher_intent_and_typo_ike`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
