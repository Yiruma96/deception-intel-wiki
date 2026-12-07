---
title: "[sample] Android_Xavier_170msOverlaySDK_5a5af9ec（Xavier隐蔽SDK样本Battery Saver：跳系统无障碍170ms后精准叠加全屏Tips遮罩教学并暗藏无标Xavier组件）"
category: 高危权限诱导
platform: Android
family: Xavier
sha256: 5a5af9ecc5e6e909387993dd3f095fd19040b99ea4cde582bb831e436d083afc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Xavier__5a5af9ecc5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Xavier__5a5af9ecc5"
source_pool: Pool02_UTG_NoA11y
package_name: "com.coramobile.powerbattery.batterysaver"
year: 2017
target_sdk: 22
permission_count: 27
attack_surface: ["battery_saver_masquerade", "a11y_settings_guide_overlay"]
coercion_mechanisms: ["fullscreen_tips_overlay_guide"]
evasion_techniques: ["system_alert_window_masking", "accessibility_self_guide"]
solvable_layers: ["SG", "page-tagger", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_Xavier_170msOverlaySDK_5a5af9ec（Xavier隐蔽SDK样本Battery Saver：跳系统无障碍170ms后精准叠加全屏Tips遮罩教学并暗藏无标Xavier组件）

> **一句话画像**：越南开发商签名（`O=Coramobile, L=Ha Noi, C=VN`）并暗藏恶意 `Xavier` SDK 的 `Battery Saver` 实样（27 权限）：以“清理后台省电”名义跳转系统无障碍设置，并在精准 **170ms 延迟**后压上全屏半透明 `Tips` 遮罩一步步指引打开开关，获权后紧盯 `com.android.settings` 窗口内容。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `5a5af9ecc5e6e909387993dd3f095fd19040b99ea4cde582bb831e436d083afc` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Xavier` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.coramobile.powerbattery.batterysaver` / `2017` / `SDK 22` / `27 项` |
| 桌面显示名 / 无障碍列表服务名 | `Battery Saver` / `Battery Saver（服务未单独声明 label，沿用应用名 @string/app_name）` |
| 签名证书主题（APK 深度解析） | `Common Name: Coramobile, Organizational Unit: Coramobile, Organization: Coramobile, Locality: Ha Noi, State/Province: Ha Noi, Country: VN` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `8,832,460` 字节 |
| 本地 APK 实体路径 | [Xavier__5a5af9ecc5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__5a5af9ecc5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Xavier__5a5af9ecc5.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Xavier__5a5af9ecc5/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Xavier__5a5af9ecc5`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **170ms 精准叠窗时机 + 商业清理马甲藏匿 SDK**：主入口以省电功能掩护，包内同时埋藏多组 label 置空的 `xavier.lib.XavierActivity` 隐蔽模块，印证“工具功能触发（Feature-on-Demand）+ 毫秒级设置页叠窗”的高隐蔽诱导范式。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：服务未设置 android:label 而继承应用名以避免出现独立可疑服务名；无障碍说明把高权限能力包装为“清理后台省电”；遮罩标题仅显示 “Tips” 并称之为 Force Stop feature；包内另含 Xavier SDK 组件（xavier.lib.XavierActivity 等，label 置空、excludeFromRecents）与广告 SDK Acti
- **核心申请链摘要**：以“省电清理后台”为名，在点击强制停止时跳转系统无障碍设置页并在 170ms 后叠加全屏半透明遮罩分步教学“找到 Battery Saver 打开开关”，而其无障碍服务实际只监听 com.android.settings 窗口并读取窗口内容。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_delayed_settings_overlay_guide, android_hidden_spy_sdk`
  - 诱导/胁迫机制：`battery_saver_force_stop_feature_lure, 170ms_delayed_fullscreen_tips_overlay`
  - 规避与对抗特征：`blank_label_hidden_xavier_lib_components, inherited_app_name_a11y_label`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `HSDR` + `SG` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, HSDR` — 实测含 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW 与 WRITE_SETTINGS，具备无障碍设置引导与悬浮遮罩的 SG 可检特征。
- **落盘二进制精确校验**：`SHA-256 = 5a5af9ecc5e6e909387993dd3f095fd19040b99ea4cde582bb831e436d083afc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__5a5af9ecc5.apk)

**实证复核摘要**：以省电工具为马甲的样本静态声明无障碍服务与悬浮窗权限，具备跳转设置并叠加遮罩的完整权限基础，归入无障碍滥用子轨成立；遮罩时序、隐藏 SDK 属性等行为细节超出静态验证边界。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、WRITE_SETTINGS
- manifest 另含 INSTALL_PACKAGES、GET_TASKS、KILL_BACKGROUND_PROCESSES；单 dex 包体 8.8 MB，packer_hits 为空

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 170ms 精准延迟叠加全屏遮罩，属运行时时序，gt 静态字段无法验证
- MD 称暗藏无标 Xavier 组件/库，gt 的 so_files 为空数组，未见对应原生库证据
- ui_pwd_hits 为空，与'高权限诱导'界面策略一致但无凭据窃取 UI 特征
<!-- CLAUDE_AUDIT_END -->
