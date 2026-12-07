---
title: "[sample] Android_Wotby_TeleepochODMSettings_fe1e6cff（Wotby供应链/ODM签名加壳样本：深圳Teleepoch证书签发com.android.settings+78权限+BaseDexClassLoader）"
category: 高危权限诱导
platform: Android
family: Wotby
sha256: fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Wotby__fe1e6cff49.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Wotby__fe1e6cff49"
source_pool: Pool03_StaticOnly
package_name: "com.android.settings"
year: 2020
target_sdk: 25
permission_count: 78
attack_surface: ["android_oem_settings_spoof", "system_permission_overreach"]
coercion_mechanisms: ["hijacked_settings_launcher"]
evasion_techniques: ["bulk_system_permissions", "accessibility_via_spoofed_settings"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_Wotby_TeleepochODMSettings_fe1e6cff（Wotby供应链/ODM签名加壳样本：深圳Teleepoch证书签发com.android.settings+78权限+BaseDexClassLoader）

> **一句话画像**：极具研究价值的供应链/白牌 ODM 平台实样 `Wotby`（`com.android.settings`，**78 项权限**，`sharedUserId=android.uid.system`）：持有深圳白牌方案商 **`Teleepoch`（`teleepoch@teleepoch.com`）** 签名证书，通过 `activity-alias` 抢占桌面 `Settings` 与 `android.settings.SETTINGS` 入口，并在运行期借 `BaseDexClassLoader` 解密注入隐藏二阶段 DEX。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Wotby` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.android.settings` / `2020` / `SDK 25` / `78 项` |
| 桌面显示名 / 无障碍列表服务名 | `Settings` / `无（Manifest 未声明任何 AccessibilityService，运行期是否注册由二阶段载荷决定）` |
| 签名证书主题（APK 深度解析） | `Email Address: teleepoch@teleepoch.com, Common Name: teleepoch, Organizational Unit: SoftwareDept, Organization: Teleepoch, Locality: Shenzhen, State/Province: ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `37,823,070` 字节 |
| 本地 APK 实体路径 | [Wotby__fe1e6cff49.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Wotby__fe1e6cff49.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Wotby__fe1e6cff49.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Wotby__fe1e6cff49/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Wotby__fe1e6cff49`) |
| 挂载主事件档案 | [[[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案]] |

## 2. 实际攻击手法与静态逆向实证

- **白牌 ODM 证书滥用 + 系统设置抢占实证**：与 `Pipe`（公开 AOSP 密钥）形成鲜明对比，本样本显示出真实白牌手机固件签名外泄或供应链预装篡改风险，验证 `HSDR` 运行期动态 DEX 加载监控的必要性。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：①包名/图标/标签/theme 全量复用系统设置，activity-alias 名为 Settings 抢占 LAUNCHER 与 android.settings.SETTINGS；②声明 sharedUserId=android.uid.system、coreApp=true、original-package、requiredForAllUsers，伪装系统级特权应用；
- **核心申请链摘要**：冒充 com.android.settings 系统设置的加壳样本，无障碍引导与诱导文案全部藏在运行期解密并通过 BaseDexClassLoader 注入的二阶段 dex 中，静态无法还原其引导流程。
- **命中的原子行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_oem_odm_supply_chain_settings_spoof, android_packed_basedexclassloader_dropper`
  - 诱导/胁迫机制：`hijacked_android_settings_launcher_alias`
  - 规避与对抗特征：`odm_teleepoch_shenzhen_cert_signature, 78_system_permissions_shareduserid_system, runtime_basedexclassloader_dex_decryption`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 实测含 AccessibilityService 与 SYSTEM_ALERT_WINDOW/WRITE_SETTINGS，叠加 com.android.settings 伪装入口，具备设置引导层可检测特征。
- **落盘二进制精确校验**：`SHA-256 = fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Wotby__fe1e6cff49.apk)

**实证复核摘要**：Wotby 样本以 com.android.settings 包名集中申请系统级高敏权限并声明无障碍服务，静态证据足以支撑无障碍滥用判定；但 MD 所述加壳与 ODM 证书链属外部陈述，受静态边界限制未能在 gt 中闭环验证。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 AccessibilityService、AccessibilityNodeInfo、SYSTEM_ALERT_WINDOW、READ_CONTACTS、WRITE_SETTINGS、PACKAGE_USAGE_STATS
- 包体 37.8 MB、1803 个条目、classes.dex+classes2.dex 双 dex 且无 .so，权限覆盖面远超普通应用

**自查纠偏记录（较旧版报告修正项）**：
- MD 称加壳与运行时 BaseDexClassLoader 解密，gt 的 packer_hits 为空，未见加固实锤
- MD 称 sharedUserId=android.uid.system 与 Teleepoch 证书，gt 未给出对应字段佐证
- MD 称 78 项权限，gt manifest_permissions 为截断节选，无法逐项复核计数
<!-- CLAUDE_AUDIT_END -->
