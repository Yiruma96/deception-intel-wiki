---
title: "[sample] Android_VideoZapisDTP_2026RehearsalHTML_39d48177（2026 Android 14俄语样本VideoZapisDTP：本地HTML预演系统权限弹窗+三步引导开启GuardAccessibilityService）"
category: 高危权限诱导
platform: Android
family: VideoZapisDTP-2026
sha256: 39d481775748ceefebd487c87e54b6023776ad2bce0d688847b14fbdc7f0851d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__39d4817757.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Unattributed__39d4817757"
source_pool: Pool03_StaticOnly
package_name: "com.devstudio.reader"
year: 2026
target_sdk: 34
permission_count: 30
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_VideoZapisDTP_2026RehearsalHTML_39d48177（2026 Android 14俄语样本VideoZapisDTP：本地HTML预演系统权限弹窗+三步引导开启GuardAccessibilityService）

> **一句话画像**：**2026 年 Android 14（`targetSdk=34`）** 俄语样本 `VideoZapisDTP` 二号变体（30 权限，AOSP 密钥）：创新采用**“权限弹窗预演（Rehearsal）”HTML 引导法**——先在本地网页逐个模拟高仿系统弹窗让用户习惯性点“允许”，最后用“三个简单步骤 + Включить”引导开启隐藏了 `Guard` 名称的 `GuardAccessibilityService`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `39d481775748ceefebd487c87e54b6023776ad2bce0d688847b14fbdc7f0851d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `VideoZapisDTP-2026` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.devstudio.reader` / `2026` / `SDK 34` / `30 项` |
| 桌面显示名 / 无障碍列表服务名 | `VideoZapisDTP` / `未设置 android:label（系统无障碍列表回退显示应用名 VideoZapisDTP，不暴露 Guard/守护语义）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `1,849,465` 字节 |
| 本地 APK 实体路径 | [Unattributed__39d4817757.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__39d4817757.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__39d4817757.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Unattributed__39d4817757/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Unattributed__39d4817757`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **心理脱敏式“假权限弹窗预演”新手法（2026）**：通过前序模拟点击降低受害者面对真系统高危告警时的心理摩擦，`page-tagger` 可直接识别 HTML 中的伪系统权限框。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 桌面名 VideoZapisDTP、包名 com.devstudio.reader、页面身份 Piski 三者互不相符；2) 无障碍服务未配置 label，借应用名掩盖 GuardAccessibilityService 的『守护/看门』性质；3) 无障碍 android:description 只写『稳定运行』，与 canRetrieveWindowContent/
- **核心申请链摘要**：冷启动即在本地 HTML 伪系统引导页中逐个『预演』权限弹窗，最后用『三个简单步骤 + Включить』教会用户进入系统无障碍设置自行打开 GuardAccessibilityService，全程以 Piski 假身份和『稳定运行』话术掩盖读屏+自动点击的真实用途。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_DISMISS_SYSTEM_WARNING, LURE_UTILITY_CLEANER_DISGUISE, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_html_permission_rehearsal_tutorial, android_sdk34_a11y_guard_service`
  - 诱导/胁迫机制：`simulated_system_dialog_rehearsal_in_html, 3_simple_steps_stability_excuse`
  - 规避与对抗特征：`targetsdk_34_three_way_identity_mismatch_piski, hidden_guardaccessibilityservice_semantic_name`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（25 DEX, 240,720 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 39d481775748ceefebd487c87e54b6023776ad2bce0d688847b14fbdc7f0851d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__39d4817757.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（25 个 DEX 共 240,720 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 25 个未加壳 DEX（总计 240,720 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
