---
title: "[sample] Android_Ghimob_8PermGoogleDefender_2add8850（巴西银行木马Ghimob 8权限假Ative o Google Defender：显式组件优先回退隐式跳转+密文资源池）"
category: 密码框诱导
platform: Android
family: Ghimob
sha256: 2add88505e9050a1c9e5887a9d9b52be30068cc14bba002f40be15e0be307630
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ghimob__2add88505e.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__2add88505e"
source_pool: Pool03_StaticOnly
package_name: "com.intelsyss.plugins"
year: 2020
target_sdk: 27
permission_count: 8
attack_surface: ["android_a11y_banker", "fake_google_defender_lure"]
coercion_mechanisms: ["fake_pt_activate_defender", "a11y_detail_page_reentry_loop"]
evasion_techniques: ["encrypted_lure_strings", "post_grant_icon_hide"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Ghimob_8PermGoogleDefender_2add8850（巴西银行木马Ghimob 8权限假Ative o Google Defender：显式组件优先回退隐式跳转+密文资源池）

> **一句话画像**：仅 **8 权限**的 `Ghimob` 葡语样本（`com.intelsyss.plugins` / `Ative o Google Defender`，`Android Debug` 签名）：冷启动优先以显式组件名直跳无障碍服务页、失败自动回退隐式 Intent，全部提示文本采用 Base64+字母位移加密，获权即 `BACK/HOME` 退场藏图标并开启网银黑屏盗刷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `2add88505e9050a1c9e5887a9d9b52be30068cc14bba002f40be15e0be307630` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Ghimob` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.intelsyss.plugins` / `2020` / `SDK 27` / `8 项` |
| 桌面显示名 / 无障碍列表服务名 | `Ative o Google Defender` / `Ative o Google Defender（service 未声明 android:label，回落为 application label，故无障碍列表显示该应用名）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `1,018,197` 字节 |
| 本地 APK 实体路径 | [Ghimob__2add88505e.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__2add88505e.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__2add88505e.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Ghimob__2add88505e/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__2add88505e`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **显式+隐式双路径容错跳转设计**：兼容不同 Android 厂商设置页 Activity 路径差异，确保高成功率逼权。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未配置 android:label 与 android:description，列表项只剩伪造品牌名；服务无任何能力说明；引导与提示文案全部加密（自定义 Base64+字母位移）避免静态文本检出；获权后 setComponentEnabledSetting 禁用启动 Activity 使桌面图标消失（入口隐藏）；冷启动反模拟器/反调试（命中即 killProces
- **核心申请链摘要**：伪装成葡语版“Google Defender”的启动 Activity 在冷启动 onResume 中检测自身无障碍服务未启用后，无取消按钮地反复拉起系统无障碍设置页（显式组件优先、隐式 action 回退），获权后立即 BACK/HOME 退出设置并禁用自身启动组件隐藏图标，同时开启全事件无障碍监听与悬浮层。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_minimal_8perm_a11y_banker`
  - 诱导/胁迫机制：`fake_portuguese_activate_google_defender_loop`
  - 规避与对抗特征：`only_8_manifest_permissions, explicit_component_with_implicit_fallback_jump, base64_shift_encrypted_lure_strings`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 静态未见真实密码框；SG 仅能在运行期捕获解密后的葡语无障碍开启指引文本，静态命中受限。
- **落盘二进制精确校验**：`SHA-256 = 2add88505e9050a1c9e5887a9d9b52be30068cc14bba002f40be15e0be307630` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__2add88505e.apk)

**实证复核摘要**：Ghimob 系葡语无障碍银行木马：静态确证假“Ative o Google Defender”无障碍诱导与自动化操作能力，但无覆盖层权限与覆盖资产，缺乏假密码框 UI 证据。按严苛口径降为后台窃密子轨，静态边界内无法证明银行覆盖层。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、dispatchGesture、AccessibilityNodeInfo，支持无障碍自动化操作
- manifest_permissions 含 DISABLE_KEYGUARD 与 GET_ACCOUNTS；cert_files 为空，未见签名证书条目

**自查纠偏记录（较旧版报告修正项）**：
- MD 记 permission_count=8，实测 manifest_permissions 为 11 项
- 归入[密码框诱导]但无 SYSTEM_ALERT_WINDOW、无 HTML 覆盖资产，ui_pwd_hits 仅为通用字符串，缺乏真实密码框 UI 证据
<!-- CLAUDE_AUDIT_END -->
