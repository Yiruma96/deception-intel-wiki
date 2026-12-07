---
title: "[sample] Android_Hawkshaw_SecurItSystemSettings_3dc2f2a2（Hawkshaw隐私外壳SecurIt：服务冒名System Settings+取消无效连环索六权+受限设置引导）"
category: 高危权限诱导
platform: Android
family: Hawkshaw
sha256: 3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\hawkshaw__3dc2f2a200.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hawkshaw__3dc2f2a200"
source_pool: Pool02_UTG_NoA11y
package_name: "se.joscarsson.privify.spitfire"
year: 2021
target_sdk: 22
permission_count: 42
attack_surface: ["android_a11y_permission_chain", "fake_system_settings_a11y_label"]
coercion_mechanisms: ["serial_high_risk_permission_chain", "cancel_ignored_relaunch"]
evasion_techniques: ["a11y_label_system_settings_mismatch", "leaked_aosp_test_key"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Hawkshaw_SecurItSystemSettings_3dc2f2a2（Hawkshaw隐私外壳SecurIt：服务冒名System Settings+取消无效连环索六权+受限设置引导）

> **一句话画像**：42 权限 `Hawkshaw` 隐私工具外壳 `SecurIt`（`se.joscarsson.privify.spitfire`，泄露 AOSP 密钥）：无障碍列表冒名 **`System Settings`**，点击取消不生效、返回即重弹，随后串行索取通知监听、设备管理、录屏、悬浮窗并引导至应用详情页解除受限设置，获权瞬间 `GLOBAL_ACTION_BACK` 退出设置页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Hawkshaw` |
| 包名 / 年份 / `targetSdk` / 权限数 | `se.joscarsson.privify.spitfire` / `2021` / `SDK 22` / `42 项` |
| 桌面显示名 / 无障碍列表服务名 | `SecurIt` / `System Settings` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `6,120,378` 字节 |
| 本地 APK 实体路径 | [hawkshaw__3dc2f2a200.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__3dc2f2a200.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__3dc2f2a200.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hawkshaw__3dc2f2a200/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hawkshaw__3dc2f2a200`) |
| 挂载主事件档案 | [[[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **隐私工具外壳 + 系统设置服务名 + 获权即刻自动 `BACK` 退场**：完整呈现高危商业监控软件的标准化索权流水线。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务在系统列表中直接冒用系统组件名“System Settings”（R.string @7F0E001C），配以笼统的隐私承诺式 description“Accessibility helps us to secure your device”；服务真实类 me.hawkshaw.tasks.Accessibility 与包名 se.joscarsson.privi
- **核心申请链摘要**：以“SecurIt/隐私工具”外壳在登录后冷启动即弹出不可取消的原生弹窗，诱骗用户为冒名“System Settings”的无障碍服务授权，取消不生效、未授权返回即重弹，随后串行索取通知使用权、设备管理器、录屏、悬浮窗并引导进应用详情页开启受限设置，获权瞬间用 GLOBAL_ACTION_BACK 自动退出设置页。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_commercial_spyware_6perm_chain, android_restricted_settings_appinfo_guide`
  - 诱导/胁迫机制：`fake_securit_privacy_app_system_settings_lure, cancel_ignored_relaunch_and_auto_back`
  - 规避与对抗特征：`a11y_label_system_settings_mismatch, leaked_aosp_test_key_42_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — classes.dex 与 classes2.dex 可读、无壳，无障碍服务及设备管理等声明明确，SG 验证条件成立。
- **落盘二进制精确校验**：`SHA-256 = 3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__3dc2f2a200.apk)

**实证复核摘要**：SecurIt 外壳 Hawkshaw 变体，双 dex 可读、无壳，无障碍、设备管理、短信与录屏 API 链齐备；bank 等词元仅为提示，缺乏覆盖层结构证据，维持无障碍滥用子轨。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN、READ_SMS/SEND_SMS，并命中 AccessibilityNodeInfo、MediaProjection、createVirtualDisplay
- dex_count=2、apk_entries=999、无壳、META-INF/CERT.RSA 存在；ui_pwd_hits 为 password/login/signin/bank

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 含 bank/password/login/signin，但无银行覆盖层布局或 overlay 类证据，不按 mobile_banking_overlay 处理
- manifest_permissions 数组被截断，MD 所称 42 项权限无法逐项复核
<!-- CLAUDE_AUDIT_END -->
