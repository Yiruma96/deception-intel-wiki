---
title: "[sample] Android_Joker_AssistiveTouchIjiami_8194f75c（Joker爱加密壳仿iOS辅助触控Assistive Touch Control Centre：借悬浮球功能门槛与绝不收集数据承诺诱开无障碍）"
category: 高危权限诱导
platform: Android
family: Joker
sha256: 8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Joker__8194f75cb3.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Joker__8194f75cb3"
source_pool: Pool03_StaticOnly
package_name: "com.kong.toouch.ass.iphoea"
year: 2021
target_sdk: 29
permission_count: 30
attack_surface: ["android_fake_assistive_touch_lure", "android_a11y_plus_mediaprojection"]
coercion_mechanisms: ["ios_style_assistive_touch_feature_gate", "no_data_collected_assurance"]
evasion_techniques: ["ijiami_commercial_packer", "numeric_placeholder_cert_claim"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Joker_AssistiveTouchIjiami_8194f75c（Joker爱加密壳仿iOS辅助触控Assistive Touch Control Centre：借悬浮球功能门槛与绝不收集数据承诺诱开无障碍）

> **一句话画像**：仿冒 iOS 风格悬浮球 **`Assistive Touch Control Centre`** 的 30 权限 `Joker` 实样（`com.kong.toouch.ass.iphoea`，数字占位证书 `CN=2, OU=3, O=4`）：采用爱加密商业壳（`ijiami.ajm + libexec.so`）加密跳转与点击逻辑，借看似极其合理的“辅助触控需要无障碍全局动作”功能门槛诱骗授权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Joker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.kong.toouch.ass.iphoea` / `2021` / `SDK 29` / `30 项` |
| 桌面显示名 / 无障碍列表服务名 | `Assistive Touch Control Centre` / `服务自身未设 android:label，系统无障碍列表以应用名“Assistive Touch Control Centre”显示，说明/摘要文本为 per_accessibil` |
| 签名证书主题（APK 深度解析） | `Common Name: 2, Organizational Unit: 3, Organization: 4, Locality: 5, State/Province: 6, Country: 3` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `6,522,147` 字节 |
| 本地 APK 实体路径 | [Joker__8194f75cb3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Joker__8194f75cb3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Joker__8194f75cb3.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Joker__8194f75cb3/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Joker__8194f75cb3`) |
| 挂载主事件档案 | [[[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案]] |

## 2. 实际攻击手法与静态逆向实证

- **高合理性伪装场景（辅助触控悬浮球）vs 商业加固异常**：说明防误报系统必须结合“签名质量 + 商业加固壳 + 隐藏空标题 Activity”来区分真正合规的悬浮球工具与恶意伪装体。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：爱加密壳（s.h.e.l.l.S / s.h.e.l.l.A + ijiami.ajm + libexec.so）隐藏全部真实逻辑；多个 Activity 使用 android:label="" 空标签（HelpActivity、DialogRateActivity、TransparentActivity）；SplashActivity 额外挂 category.HOME 
- **核心申请链摘要**：以 iOS 风格“Assistive Touch Control Centre”辅助触控工具为外壳，用系统无障碍列表中的“全局动作+不会收集任何个人信息”说明与“Find and activate Assistive Touch to use this feature”功能门槛文案引导用户开启无障碍服务，真实跳转/遮罩/拒权重试逻辑被爱加密壳加密，需运行期 UTG 取证。
- **命中的原子行为模式标签**：`CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_UTILITY_CLEANER_DISGUISE, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_assistive_touch_utility_lure, android_ijiami_packed_a11y_trojan`
  - 诱导/胁迫机制：`ios_style_assistive_touch_feature_gate_lure, no_personal_data_collected_assurance`
  - 规避与对抗特征：`ijiami_ajm_libexec_so_commercial_packer, numeric_cert_cn_2_ou_3_o_4_30_perms, multiple_empty_label_activities`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — packer_hits 实测命中 libexecmain 且 assets/ijm_lib 含爱加密 libexec.so，按静态边界铁律禁止盲标 SG；仅 manifest 权限可作弱信号，不入可解层。
- **落盘二进制精确校验**：`SHA-256 = 8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Joker__8194f75cb3.apk)

**实证复核摘要**：manifest 与壳资源实测证实无障碍服务、节点遍历、设备管理器与 MediaProjection 组合，符合仿辅助触控功能门槛诱导开启无障碍的手法；爱加密壳使行为细节不可静态还原，证据仅覆盖元数据与壳布局边界。

**本地磁盘实测证据锚点**：
- 实测 a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo、BIND_DEVICE_ADMIN、SYSTEM_ALERT_WINDOW、MediaProjection、createVirtualDisplay
- packer_hits 命中 libexecmain，so 实测含 assets/ijm_lib/{armeabi,x86,x86_64,arm64-v8a}/libexec.so 与 libnativelib.so，证书 META-INF/SMIL.RSA，单 classes.dex 壳结构

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称数字占位证书 CN=2,OU=3,O=4，ground_truth 仅显示证书文件 META-INF/SMIL.RSA，证书主题未在实测事实中核验
- ui_pwd_hits 实测含 password/login/signin/credential/bank 等字符串，但属壳内字符串命中，不足以确证存在真实 UI 密码框，故不按密码诱导子类处理
- packer_hits 非空（libexecmain）且主逻辑藏于爱加密壳内，MD 所述悬浮球首屏文案与承诺等 UI 层证据超出静态边界
<!-- CLAUDE_AUDIT_END -->
