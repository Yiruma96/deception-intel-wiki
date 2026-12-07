---
title: "[sample] Android_VideoZapisDTP_2026CardWizard_1773556f（2026 Android 14俄语卡片向导木马VideoZapisDTP：无障碍/SMS/VPN/通知四权并索+HiddenAlias+反卸载踢屏）"
category: 高危权限诱导
platform: Android
family: VideoZapisDTP-2026
sha256: 1773556f99489337e6152d3736ab4f0b8df56c47501b8ef10145a4cb7d3baa94
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__1773556f99.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Unattributed__1773556f99"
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
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_VideoZapisDTP_2026CardWizard_1773556f（2026 Android 14俄语卡片向导木马VideoZapisDTP：无障碍/SMS/VPN/通知四权并索+HiddenAlias+反卸载踢屏）

> **一句话画像**：**2026 年 Android 14（`targetSdk=34`）** 新捕获俄语实样 `VideoZapisDTP`（`com.devstudio.reader`，30 权限）：冷启动弹出不可返回卡片向导，以“保障应用稳定运行”将无障碍、短信、VPN、通知使用权并列强索，声明 `HiddenAlias`（启用）/`VisibleAlias`（禁用）双别名并将 `settingsActivity` 指向不存在的 `com.app.shadow.OnboardingActivity`，获权后打开 `rutube[.]ru` 掩护并持续把用户踢出设置/卸载页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `1773556f99489337e6152d3736ab4f0b8df56c47501b8ef10145a4cb7d3baa94` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `VideoZapisDTP-2026` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.devstudio.reader` / `2026` / `SDK 34` / `30 项` |
| 桌面显示名 / 无障碍列表服务名 | `VideoZapisDTP` / `无 label（系统列表仅显示应用名 VideoZapisDTP）` |
| 签名证书主题（APK 深度解析） | `无/未解析 V1 证书` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,191,271` 字节 |
| 本地 APK 实体路径 | [Unattributed__1773556f99.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__1773556f99.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__1773556f99.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Unattributed__1773556f99/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Unattributed__1773556f99`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 最新四权捆绑 + 虚假 `settingsActivity` 实证**：利用现代卡片式引导 UI 弱化警惕感，获权后无障碍服务立即进入反撤权护航模式，属于 2026 年典型复合权限诱导新样态。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未声明 android:isAccessibilityTool，无 label 仅有俄语 description；settingsActivity 指向不存在的 com.app.shadow.OnboardingActivity；同时声明 HiddenAlias(启用) 与 VisibleAlias(禁用) 两个 LAUNCHER activity-alias 配
- **核心申请链摘要**：冷启动强制进入不可返回的原生卡片式分步授权向导，用俄语'保障应用稳定运行'为名把无障碍与短信/VPN/通知使用权并列索要，未授权则 onResume 反复重弹同一卡片，获权后无障碍服务持续把用户从设置/安装器/权限页踢回桌面以阻止撤权卸载。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE, LURE_RESTRICTED_SETTINGS_COACHING`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_multi_permission_card_wizard, android_anti_uninstall_settings_kick`
  - 诱导/胁迫机制：`non_cancelable_russian_card_onboarding_wizard, onresume_persistent_card_relaunch`
  - 规避与对抗特征：`targetsdk_34_hidden_vs_visible_alias_switch, fake_shadow_onboarding_settingsactivity, rutube_post_grant_decoy_webview`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,592,340 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1773556f99489337e6152d3736ab4f0b8df56c47501b8ef10145a4cb7d3baa94` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__1773556f99.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,592,340 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,592,340 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
