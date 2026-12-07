---
title: "[sample] Android_Joker_StarLabelIgnoreWarning_162ee177（Joker流氓安全工具：星号装饰★★Antivirus Security★★+说明文直教忽略系统隐私警告+2.5秒重跳）"
category: 高危权限诱导
platform: Android
family: Joker
sha256: 162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Joker__162ee177de.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Joker__162ee177de"
source_pool: Pool02_UTG_NoA11y
package_name: "com.anti.mysecurity"
year: 2019
target_sdk: 28
permission_count: 71
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Joker_StarLabelIgnoreWarning_162ee177（Joker流氓安全工具：星号装饰★★Antivirus Security★★+说明文直教忽略系统隐私警告+2.5秒重跳）

> **一句话画像**：71 权限 `Joker` 系流氓安全应用（`com.anti.mysecurity`）：用醒目星号装饰无障碍服务名为 **`★★Antivirus Security★★`** 吸引点击，并在系统 `android:description` 直接教唆“若收到隐私警告请忽略”，底层却声明 `typeAllMask + canRetrieveWindowContent=true` 全局监控，配合底部仿已开启开关浮层与 2.5 秒定时器循环重跳。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Joker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.anti.mysecurity` / `2019` / `SDK 28` / `71 项` |
| 桌面显示名 / 无障碍列表服务名 | `Antivirus Security` / `★★Antivirus Security★★` |
| 签名证书主题（APK 深度解析） | `Common Name: Unknown, Organizational Unit: Unknown, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: Unknown` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `11,785,112` 字节 |
| 本地 APK 实体路径 | [Joker__162ee177de.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Joker__162ee177de.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Joker__162ee177de.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Joker__162ee177de/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Joker__162ee177de`) |
| 挂载主事件档案 | [[[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案]] |

## 2. 实际攻击手法与静态逆向实证

- **视觉符号诱导 + 官方说明栏反教唆**：利用系统无障碍说明栏的合法展示位直接消解 Android 原生高危警告心理防线，同时命中 `page-tagger`（仿开关浮层）与 `3B-Agent`（反警告教唆语义）。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 用 ★★ 星号包裹以在系统服务列表中视觉突出；android:description 声称仅用于电池优化并预先要求“若收到隐私警告请忽略”，与配置中 typeAllMask + canRetrieveWindowContent=true 的全局监听能力不符；PermissionGuideActivity 用 clickable=false 且 che
- **核心申请链摘要**：以“延长电池续航、绝不收集个人信息”话术包装 ★★Antivirus Security★★ 无障碍服务，用底部仿系统已开启开关浮层配合业务页红点引导跳转系统无障碍列表，并在用户返回后由 2.5 秒定时器判定仍停留在设置页即自动重跳，形成无取消入口的拒权循环。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_DISMISS_SYSTEM_WARNING, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_toggle_overlay_guide, android_a11y_description_warning_dismissal`
  - 诱导/胁迫机制：`fake_battery_boost_privacy_guarantee_lure, explicit_ignore_privacy_warning_coaching, 2_5s_timer_refusal_loop`
  - 规避与对抗特征：`unicode_star_highlighted_a11y_label, unknown_all_fields_cert_71_perms`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（4 DEX, 15,338,724 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Joker__162ee177de.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（4 个 DEX 共 15,338,724 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 4 个未加壳 DEX（总计 15,338,724 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
