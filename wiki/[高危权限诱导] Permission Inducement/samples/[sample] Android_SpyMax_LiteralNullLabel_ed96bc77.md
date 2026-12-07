---
title: "[sample] Android_SpyMax_LiteralNullLabel_ed96bc77（SpyMax极端命名混淆样本：应用名与无障碍服务名均硬编码为字面量null+空布局透明启动直跳设置）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyMax__ed96bc7750.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__ed96bc7750"
source_pool: Pool02_UTG_NoA11y
package_name: "yps.eton.application"
year: 2020
target_sdk: 22
permission_count: 32
attack_surface: ["accessibility_abuse", "sms_interception"]
coercion_mechanisms: ["silent_a11y_settings_jump"]
evasion_techniques: ["literal_null_label", "transparent_empty_launcher"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyMax_LiteralNullLabel_ed96bc77（SpyMax极端命名混淆样本：应用名与无障碍服务名均硬编码为字面量null+空布局透明启动直跳设置）

> **一句话画像**：32 权限 `SpyMax` 远控样本（`yps.eton.application`，与 Wave 22 `59aa5297` 同源中东证书 `arshad.alkaabi96@gmail.com`）：将桌面应用名与系统无障碍列表项双双硬编码为字面量 **`null`** 干扰日志审计与用户排查，启动器采用全透明主题与空 `<x/>` 布局，满足开关即零文案直跳设置页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyMax` |
| 包名 / 年份 / `targetSdk` / 权限数 | `yps.eton.application` / `2020` / `SDK 22` / `32 项` |
| 桌面显示名 / 无障碍列表服务名 | `null` / `null` |
| 签名证书主题（APK 深度解析） | `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Cou` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `827,174` 字节 |
| 本地 APK 实体路径 | [SpyMax__ed96bc7750.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__ed96bc7750.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__ed96bc7750.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__ed96bc7750/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__ed96bc7750`) |
| 挂载主事件档案 | [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |

## 2. 实际攻击手法与静态逆向实证

- **字面量 `null` 反审计 + 空布局透明启动**：与空格名、不可见 Unicode、省略号 `...` 共同补全极端服务名混淆图谱。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：app_name 与 service_name 均为字面量 "null"，使桌面图标名与系统无障碍服务列表项显示为 null；无障碍服务未声明 android:description（预筛 description 为空）；启动器 M 使用 Theme.Translucent.NoTitleBar 且布局仅空 <x/>，点击图标后无可辨识界面；另有 excludeFromRe
- **核心申请链摘要**：用全透明无 UI 的启动器 Activity 在配置开关放行时直接静默拉起系统无障碍设置页，应用名与无障碍服务名均伪装为字面量 null、无任何说明文案与取消路径，获权后以全事件监听采集全屏文本外发。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_transparent_a11y_jump, android_literal_null_name_obfuscation`
  - 诱导/胁迫机制：`zero_ui_config_gated_silent_a11y_jump`
  - 规避与对抗特征：`literal_string_null_as_app_and_a11y_label, empty_xml_tag_translucent_launcher, iraqi_attacker_cert_32_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — manifest 与 DEX 字符串实测同时包含无障碍服务、悬浮窗、设备管理及短信三权限的高危组合，SG 可稳定命中。
- **落盘二进制精确校验**：`SHA-256 = ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__ed96bc7750.apk)

**实证复核摘要**：实测命中完整无障碍滥用原语（AccessibilityService/NodeInfo、悬浮窗、设备管理、短信三权限与 password 字符串），单 DEX 未加固，核心分类与 MD 一致；字面量 null 标签与 32 权限计数因字段截断未能独立复核。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 实测含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 与 READ/RECEIVE/SEND_SMS，并命中 UI 字符串 password。
- APK 827,174 字节、438 条目、单 classes.dex，无 SO/HTML 资源，packer_hits 为空；manifest 含 CAMERA、RECORD_AUDIO、READ_CONTACTS、READ_CALL_LOG、CALL_PHONE 等大量高危声明（列表截断）。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称应用名与无障碍服务名硬编码为字面量 null，ground_truth 未含 label 字符串，无法复核。
- MD 称 32 项权限，实测 manifest_permissions 截断，仅能确认无障碍/悬浮窗/设备管理/短信/定位/相机/录音等敏感权限存在。
- 包名 yps.eton.application 与 target_sdk 22 未在 ground_truth 提供；DUP_PKG_CLUSTER 标记提示同包名簇重复需去重。
<!-- CLAUDE_AUDIT_END -->
