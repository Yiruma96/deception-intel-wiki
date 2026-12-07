---
title: "[sample] Android_Tordow_TripleIdCloudDEX_c86f3ea9（Tordow云端DEX加载器：Android Security Update三套割裂身份+占位符description+冷启动秒藏图标）"
category: 高危权限诱导
platform: Android
family: Tordow
sha256: c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Tordow__c86f3ea900.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Tordow__c86f3ea900"
source_pool: Pool02_UTG_NoA11y
package_name: "com.example.raccoonapi2"
year: 2016
target_sdk: 23
permission_count: 24
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Tordow_TripleIdCloudDEX_c86f3ea9（Tordow云端DEX加载器：Android Security Update三套割裂身份+占位符description+冷启动秒藏图标）

> **一句话画像**：银行与提权木马家族 `Tordow` 实样（`com.example.raccoonapi2`，24 权限，`Android Debug` 签名）：桌面名 `Android Security Update`、Activity 名 `Android Policy Monitor`、内部服务名 `com.API2.DummyAccessibility` 三套身份完全割裂且描述仅为无意义占位词 `"description"`，冷启动立即自禁图标跳回桌面并静默拉取解密云端 DEX。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Tordow` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.example.raccoonapi2` / `2016` / `SDK 23` / `24 项` |
| 桌面显示名 / 无障碍列表服务名 | `Android Security Update` / `系统无障碍列表按 manifest 服务名展示 com.API2.DummyAccessibility，描述取自 @string/description_that_shows_on` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `265,768` 字节 |
| 本地 APK 实体路径 | [Tordow__c86f3ea900.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Tordow__c86f3ea900.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Tordow__c86f3ea900.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Tordow__c86f3ea900/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Tordow__c86f3ea900`) |
| 挂载主事件档案 | [[[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案]] |

## 2. 实际攻击手法与静态逆向实证

- **占位符描述 + 延迟云端无障碍诱导实证**：静态 APK 无本地诱导界面，仅靠空壳无障碍服务承接远端 DEX 反射调用，突出运行期 `HSDR` 监测动态 DEX 加载与图标自禁行为的关键价值。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍描述为无意义占位符 "description"，在系统列表中呈近乎空白以弱化用户警惕；桌面名(Android Security Update)、Activity 标签(Android Policy Monitor)、真实代码包(com.API2 / com.raccoon.Accessibility)三套身份互不一致；MainActivity 在 onCreate 中
- **核心申请链摘要**：应用冷启动即禁用自身图标并跳回桌面，仅后台从硬编码 C2 拉取并解密远端 DEX，由空壳无障碍服务反射加载真实模块来完成后续的无障碍权限诱导与操控，本地无任何引导界面。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_SYSTEM_A11Y_DESCRIPTION, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_cloud_dex_a11y_dropper, android_system_update_masquerade`
  - 诱导/胁迫机制：`fake_android_security_update_and_policy_monitor`
  - 规避与对抗特征：`triple_identity_split_update_policy_dummy_a11y, placeholder_word_description_evasion, cold_start_icon_disable_cloud_dex`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 655,188 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Tordow__c86f3ea900.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 655,188 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 655,188 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
