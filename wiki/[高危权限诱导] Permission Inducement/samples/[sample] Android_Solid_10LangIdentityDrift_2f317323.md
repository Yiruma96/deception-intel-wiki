---
title: "[sample] Android_Solid_10LangIdentityDrift_2f317323（Solid 91权限清理木马：10语种身份漂移Power Cleaner变身ScreenLock+1秒手指动画遮罩+强行停止防卸载）"
category: 高危权限诱导
platform: Android
family: Solid-CleanerCluster
sha256: 2f31732396340b430c65f4f7296d42f2057e28eb90002cb71874b44774cd1ade
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\solid__2f31732396.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\solid__2f31732396"
source_pool: Pool02_UTG_NoA11y
package_name: "com.antivirus.power.cleaner"
year: 2018
target_sdk: 22
permission_count: 91
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Solid_10LangIdentityDrift_2f317323（Solid 91权限清理木马：10语种身份漂移Power Cleaner变身ScreenLock+1秒手指动画遮罩+强行停止防卸载）

> **一句话画像**：申领 **91 项权限**（`targetSdk=22`）的 `Solid` 清理木马实样（`com.antivirus.power.cleaner`）：默认英文显示 `Power Cleaner`，但在西/法/葡/俄/印/越/日/韩/泰等 9 种语言下桌面身份自动漂移为**“屏幕锁”**；点击授权后 1 秒压上仿无障碍列表半透明手指动画遮罩并 500ms 轮询重拉，获权后自动点击“强行停止”对抗卸载。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `2f31732396340b430c65f4f7296d42f2057e28eb90002cb71874b44774cd1ade` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Solid-CleanerCluster` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.antivirus.power.cleaner` / `2018` / `SDK 22` / `91 项` |
| 桌面显示名 / 无障碍列表服务名 | `Power Cleaner` / `Power Cleaner（service android:label=@string/app_name）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `10,602,577` 字节 |
| 本地 APK 实体路径 | [solid__2f31732396.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/solid__2f31732396.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\solid__2f31732396.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/solid__2f31732396/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\solid__2f31732396`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **跨家族同源签名团伙实证**：本样本与同波次 `ewind`（`5dc15341`）、`hiddad`（`d57d8523`）共享完全一致的伪造 `CN=Android, O=Google Inc.` 证书、`targetSdk=22` 与 89–91 项权限模板，揭露工业化换皮清理木马流水线。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：多语言 label 漂移：默认 Power Cleaner，但 es/fr/pt/ru/hi/vi/ja/ko/th 的 app_name 为“屏幕锁”类名称，按系统语言呈现不同身份；无障碍说明 boost_tag_acc_kill_service_description 用整段文字强调隐私安全，并显式写明“You can have the privacy warning 
- **核心申请链摘要**：该应用在“权限中心”页把无障碍权限包装成提升安全等级的必要项，点击后跳系统无障碍设置页，并在 1 秒后压上一屏仿系统无障碍列表的半透明遮罩（含假开关与手指动画）引导用户开启，拒绝则 500ms 轮询并反复重建引导页，获权后用无障碍事件在应用详情页自动点“强行停止”以对抗卸载。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_UTILITY_CLEANER_DISGUISE, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_settings_finger_animation_overlay, android_anti_uninstall_force_stop`
  - 诱导/胁迫机制：`security_level_permission_center_lure, 1s_fake_switch_finger_overlay_plus_500ms_polling`
  - 规避与对抗特征：`10_language_app_name_drift_cleaner_to_screenlock, forged_google_inc_cert_shared_with_ewind_hiddad, 91_permissions_targetsdk_22`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 12,667,684 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 2f31732396340b430c65f4f7296d42f2057e28eb90002cb71874b44774cd1ade` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/solid__2f31732396.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 12,667,684 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 12,667,684 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
