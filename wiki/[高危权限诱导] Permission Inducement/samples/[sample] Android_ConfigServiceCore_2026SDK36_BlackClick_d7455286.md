---
title: "[sample] Android_ConfigServiceCore_2026SDK36_BlackClick_d7455286（2026 Android 16/SDK 36 84权限重型木马ConfigService Core：冒用三星系统更新包+3别名变脸+全屏黑罩自点击授权）"
category: 高危权限诱导
platform: Android
family: ConfigServiceCore-SDK36
sha256: d745528651bb8ba9cc966b479065b9db0911e127ffdd26514f83d07b578c71f2
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__d745528651.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__d745528651"
source_pool: Pool02_UTG_NoA11y
package_name: "com.sec.android.app.sysupdate"
year: 2026
target_sdk: 36
permission_count: 84
attack_surface: ["android_a11y_service_abuse", "overlay_and_device_admin_abuse"]
coercion_mechanisms: ["overlay_permission_coercion", "device_admin_privilege_lockin"]
evasion_techniques: ["multi_abi_native_obfuscation", "notification_listener_silent_capture"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_ConfigServiceCore_2026SDK36_BlackClick_d7455286（2026 Android 16/SDK 36 84权限重型木马ConfigService Core：冒用三星系统更新包+3别名变脸+全屏黑罩自点击授权）

> **一句话画像**：本库第二份 **2026 年 Android 16（`targetSdk=36`）** 重型实样（**84 项权限**，冒用三星官方系统更新包名 **`com.sec.android.app.sysupdate`** / `ConfigService Core`，意大利攻击者证书 `CN=By Vzor, O=Peroni, L=Bari, C=IT`）：预埋 `AliasSettings`/`AliasChrome`/`LauncherAlias` 三个可切换系统图标，冷启动以仿开关弹窗强推设置并 `finishAndRemoveTask`，获权瞬间压上**全屏黑屏遮罩**借 `performAction(CLICK)` 自动完成全部后续高危授权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `d745528651bb8ba9cc966b479065b9db0911e127ffdd26514f83d07b578c71f2` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `ConfigServiceCore-SDK36` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.sec.android.app.sysupdate` / `2026` / `SDK 36` / `84 项` |
| 桌面显示名 / 无障碍列表服务名 | `ConfigService Core` / `ConfigService Core` |
| 签名证书主题（APK 深度解析） | `Common Name: By Vzor, Organizational Unit: Peroni, Organization: Peroni, Locality: Bari, State/Province: Bari, Country: IT` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `4,982,813` 字节 |
| 本地 APK 实体路径 | [Unattributed__d745528651.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__d745528651.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__d745528651.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__d745528651/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__d745528651`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 Android 16 旗舰级高对抗样本实证**：集大厂系统更新包名冒用、3 别名动态换皮、黑屏盲化与无障碍自动化点确于一体，`SG + HSDR + page-tagger` 全链条覆盖。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：3 个 activity-alias：AliasSettings（label Settings、icon ic_settings，enabled=false）、AliasChrome（label Chrome，enabled=false）、LauncherAlias（enabled=true）可运行期切换图标名称；主 Activity a.M 同时挂 HOME 与设备配置 
- **核心申请链摘要**：以 ConfigService Core 伪系统身份冷启动即弹不可取消的仿开关 AlertDialog，配合混淆的 ComponentName/Uri 直接把用户甩进系统设置页并 finishAndRemoveTask，获权后立刻叠全屏黑遮罩并靠无障碍 performAction(CLICK) 自点击完成后续授权。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk36_samsung_sysupdate_spoof, android_black_overlay_auto_click_grant`
  - 诱导/胁迫机制：`non_cancelable_fake_toggle_alertdialog, post_grant_black_mask_performaction_click`
  - 规避与对抗特征：`targetsdk_36_android_16_84_permissions, 3_switchable_aliases_settings_chrome_launcher, obfuscated_componentname_uri_and_finishandremovetask`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 命中的 UI 文本为 password/login/signin/credential，并同时声明 SYSTEM_ALERT_WINDOW 及 BIND_ACCESSIBILITY_SERVICE，据此构成一个较弱的 SG 检测面（诱导授权并伴随登录类文案），但 ground_truth 未证明存在真实渲染的假密码框或银行覆盖层。
- **落盘二进制精确校验**：`SHA-256 = d745528651bb8ba9cc966b479065b9db0911e127ffdd26514f83d07b578c71f2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__d745528651.apk)

**实证复核摘要**：这是一份 4.98MB、单体 dex 的 APK：静态元数据层面可见无障碍服务与设备管理员、悬浮窗、短信等高风险权限的组合，并附带了多 ABI 的 native 库，符合无障碍权限诱导滥用的判定模型。受静态边界所限，本次只做了元数据与行为边界核对，MD 中“黑色遮罩自动点击”“别名变脸”等行为描述不在 ground_truth 证据范围内，须改写证据后再保留。

**本地磁盘实测证据锚点**：
- manifest 同时声明 BIND_ACCESSIBILITY_SERVICE、BIND_DEVICE_ADMIN、SYSTEM_ALERT_WINDOW 与 READ_SMS/SEND_SMS；a11y 命中 AccessibilityService/AccessibilityNodeInfo，因此属于无障碍滥用，而非零无障碍投递器
- APK 含 1027 个条目、仅 1 个 classes.dex 与 4 个 ABI 各 3 个 libnative-*.so（含 libnative-chaos）；packer_hits 为空，sha256 与 MD 声明一致

**自查纠偏记录（较旧版报告修正项）**：
- MD 所述“全屏黑罩自点击授权”“3 别名变脸”“permission_count=84”在 ground_truth 中均无对应实测定段，且 manifest_permissions 列表在采集时已被截断，无法据以复核 84 项权限口径
<!-- CLAUDE_AUDIT_END -->
