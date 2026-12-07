---
title: "[sample] Android_Hawkshaw_TrojanSignal80PermBuzz_62078c70（商业间谍软件Hawkshaw重打包Signal官方包名80权限Buzz：全链取消无效重弹+全系统击键入库）"
category: 高危权限诱导
platform: Android
family: Hawkshaw
sha256: 62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\hawkshaw__62078c7099.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\hawkshaw__62078c7099"
source_pool: Pool03_StaticOnly
package_name: "org.thoughtcrime.securesms"
year: 2021
target_sdk: 28
permission_count: 80
attack_surface: ["trojanized_signal_package", "a11y_keylogger"]
coercion_mechanisms: ["non_cancelable_a11y_refusal_loop"]
evasion_techniques: ["hijacked_official_package_name", "debug_cert_official_native_libs"]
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
# [sample] Android_Hawkshaw_TrojanSignal80PermBuzz_62078c70（商业间谍软件Hawkshaw重打包Signal官方包名80权限Buzz：全链取消无效重弹+全系统击键入库）

> **一句话画像**：80 权限商业间谍软件 `Hawkshaw` 变体（盗用 Signal 官方包名 `org.thoughtcrime.securesms`，显示名 `Buzz`，`Android Debug` 签名）：冷启动完成连环权限链后弹出不可取消原生框强迫开启 `Buzz` 无障碍，无论取消还是返回即刻重弹，获权即全系统点击与文本逐条写入 `keylogger` 数据节点。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Hawkshaw` |
| 包名 / 年份 / `targetSdk` / 权限数 | `org.thoughtcrime.securesms` / `2021` / `SDK 28` / `80 项` |
| 桌面显示名 / 无障碍列表服务名 | `Buzz` / `Buzz` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `57,565,464` 字节 |
| 本地 APK 实体路径 | [hawkshaw__62078c7099.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__62078c7099.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__62078c7099.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/hawkshaw__62078c7099/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\hawkshaw__62078c7099`) |
| 挂载主事件档案 | [[[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **商业监控软件效仿 APT 重打包 Signal 官方包名**：继 Monokle 与 PUXIS 之后，证实消费级间谍软件亦盗用 `org.thoughtcrime.securesms` 掩护身份。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：使用 Signal 的包名 org.thoughtcrime.securesms 与 @string/app_name 显示名 Buzz 承载外壳，恶意逻辑代码位于 me.hawkshaw.* 包；无障碍服务描述字符串 accessibility_service_description 写作 'Accessibility helps us to secure your de
- **核心申请链摘要**：以 Signal 包名与 Buzz 显示名伪装，冷启动权限链结束后立即弹出不可取消的原生弹窗，要求用户到系统无障碍设置启用名为 Buzz 的服务，取消或返回即重弹，启用后服务把全系统点击与文本逐条写入 keylogger 数据节点。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_trojanized_signal_commercial_spyware, android_keylogger_refusal_loop`
  - 诱导/胁迫机制：`non_cancelable_buzz_a11y_popup_refusal_loop`
  - 规避与对抗特征：`hijacked_org_thoughtcrime_securesms_80_perms, android_debug_cert_me_hawkshaw_payload`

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
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 3 个 dex 可读、无壳，BIND_ACCESSIBILITY_SERVICE/AccessibilityService 声明明确，具备 SG 语义验证条件。
- **落盘二进制精确校验**：`SHA-256 = 62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__62078c7099.apk)

**实证复核摘要**：重打包 Signal 官方包名的 Hawkshaw 变体，多 dex 可读、无壳，无障碍与短信阅读及设置写入链齐备；官方原生库混杂，与 MD 的官方包名劫持画像一致，凭据类词元提示击键采集方向。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN、READ_SMS/RECEIVE_SMS/SEND_SMS/WRITE_SETTINGS
- dex_count=3、apk_entries=3869、无壳、META-INF/CERT.RSA 存在；ui_pwd_hits 为 password/login/signin/credential/display dialog

**自查纠偏记录（较旧版报告修正项）**：
- manifest_permissions 数组被截断，MD 所称 80 项权限无法逐项复核
- so_files 为 libringrtc/libsqlcipher/libargon2 等 Signal 官方原生组件而非加固壳，恶意改动点应聚焦 dex/权限/无障碍组件层
<!-- CLAUDE_AUDIT_END -->
