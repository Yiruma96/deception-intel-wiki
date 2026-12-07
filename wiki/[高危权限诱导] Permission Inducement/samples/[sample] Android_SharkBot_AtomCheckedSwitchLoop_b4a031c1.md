---
title: "[sample] Android_SharkBot_AtomCheckedSwitchLoop_b4a031c1（SharkBot清理木马Atom Clean-Booster：空行挤警告+假已开启Switch遮罩+获权自动BACK退场与云脚本点击）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SharkBot__b4a031c108.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__b4a031c108"
source_pool: Pool02_UTG_NoA11y
package_name: "com.abbondioendrizzi.tools.supercleaner"
year: 2022
target_sdk: 30
permission_count: 32
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SharkBot_AtomCheckedSwitchLoop_b4a031c1（SharkBot清理木马Atom Clean-Booster：空行挤警告+假已开启Switch遮罩+获权自动BACK退场与云脚本点击）

> **一句话画像**：32 权限 `SharkBot` 清理木马实样（`Atom Clean-Booster, Antivirus`，伪造 `O=Google Inc.` 证书）：无障碍说明插入多空行挤开系统警告并夹带 `Accessiblility/warinings/orther` 错拼，点击 `Grant Now` 后压入 `checked=true, clickable=false` 假系统开关遮罩，获权即自动 `BACK` 退场按云端 ATS 脚本自动化转账。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SharkBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.abbondioendrizzi.tools.supercleaner` / `2022` / `SDK 30` / `32 项` |
| 桌面显示名 / 无障碍列表服务名 | `Atom Clean-Booster, Antivirus` / `Atom Clean-Booster, Antivirus（服务 android:label 直接复用 @string/app_name，未声明独立无障碍服务名）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `14,841,511` 字节 |
| 本地 APK 实体路径 | [SharkBot__b4a031c108.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SharkBot__b4a031c108.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SharkBot__b4a031c108.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__b4a031c108/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__b4a031c108`) |
| 挂载主事件档案 | [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |

## 2. 实际攻击手法与静态逆向实证

- **空行盲化 + 假已开开关 + 云脚本自动点击三联机制**：全方位命中 `SG`（空行/伪签名）、`page-tagger`（假开关）与 `HSDR`（自动退场）。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍描述中插入大量空行与换行挤开系统警告文案（"Tap on top right use to Accessiblility service." 后接多空行），并用错拼 warinings/orther 规避关键词；无障碍服务 label 复用应用名以隐藏真实用途；遮罩层用 checked=true 且 clickable=false 的 SwitchCompat 伪造系
- **核心申请链摘要**：以清理工具外壳，冷启动/回前台即弹不可跳过的授权弹窗，点 Grant Now 后跳系统无障碍设置并同时压入伪装系统开关的悬浮遮罩层，获权后由无障碍服务自动 BACK 退出设置页并按云端脚本自动点按。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_DISMISS_SYSTEM_WARNING, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_checked_switch_overlay, android_cloud_script_ats_clicker`
  - 诱导/胁迫机制：`grant_now_non_skippable_popup_plus_switch_mask`
  - 规避与对抗特征：`blank_lines_pushing_warning_plus_warinings_typo, checked_true_clickable_false_fake_switch, forged_google_inc_cert_32_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,153,448 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SharkBot__b4a031c108.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,153,448 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,153,448 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
