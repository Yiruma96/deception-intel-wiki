---
title: "[sample] Android_GoldDigger_2025SKYAirlineDualEvasion_ba43c41c（2025 GoldFactory智利航司SKY Airline：伪造isAccessibilityTool+Manifest属性污染+DPT壳三重对抗）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GoldDigger__ba43c41c76.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__ba43c41c76"
source_pool: Pool02_UTG_NoA11y
package_name: "com.tfwyp.ghdtyi.jwrr.dhak"
year: 2025
target_sdk: 32
permission_count: 49
attack_surface: ["airline_brand_impersonation", "accessibility_overlay_banking"]
coercion_mechanisms: ["numbered_a11y_coaching_lure"]
evasion_techniques: ["isaccessibilitytool_forgery", "manifest_attribute_pollution"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_GoldDigger_2025SKYAirlineDualEvasion_ba43c41c（2025 GoldFactory智利航司SKY Airline：伪造isAccessibilityTool+Manifest属性污染+DPT壳三重对抗）

> **一句话画像**：2025 年仿冒智利低成本航司 **`SKY Airline`** 的 `GoldFactory` 高对抗实样（`com.tfwyp.ghdtyi.jwrr.dhak`，49 权限，SDK 32，标志性 `CN=Th` MD5 证书）：同步叠加 **DPT 加壳 + Manifest 畸形属性污染 + `isAccessibilityTool="true"` 伪造**三重反分析与反系统告警机制，借编号式分步文案诱导开启全权无障碍。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.tfwyp.ghdtyi.jwrr.dhak` / `2025` / `SDK 32` / `49 项` |
| 桌面显示名 / 无障碍列表服务名 | `SKY Airline` / `SKY Airline` |
| 签名证书主题（APK 深度解析） | `Common Name: Th, Organizational Unit: 1cbb1730e65c478da3fce0e23cf2ee9f, Organization: 1cbb1730e65c478da3fce0e23cf2ee9f, Locality: 1cbb1730e65c478da3fce0e23cf2ee` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `17,589,624` 字节 |
| 本地 APK 实体路径 | [GoldDigger__ba43c41c76.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__ba43c41c76.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__ba43c41c76.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__ba43c41c76/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__ba43c41c76`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **单样本三重静态对抗叠加实证**：证明 `GoldFactory` 产线在 2025 年拉美航司波次中已将系统标识伪造与二进制 XML 污染常态化组合。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍配置显式伪造 android:isAccessibilityTool="true" 以隐藏系统隐私警告；无障碍 description 资源（@7F10001B）无任何真实用途说明；android:label 直接复用应用名资源 @7F100074，使系统无障碍列表项与桌面图标同名；Manifest 注入非法属性名 ________manifest____androi
- **核心申请链摘要**：SKY Airline 伪装样本经 DPT 壳加密载荷实现无障碍引导：服务配置伪造 isAccessibilityTool="true"、事件与反馈类型全开并可读窗口内容/模拟手势，配合资源内编号式分步教学文案（含"辅助功能模式 启用访问"与跳系统设置锚点）诱导用户开启无障碍，引导界面代码本身不可静态还原。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_RESTRICTED_SETTINGS_COACHING, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_FAKE_IS_ACCESSIBILITY_TOOL, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_airline_brand_banking_trojan, android_fake_isaccessibilitytool_and_manifest_pollution`
  - 诱导/胁迫机制：`fake_sky_airline_numbered_a11y_coaching`
  - 规避与对抗特征：`forged_isaccessibilitytool_true_plus_manifest_attr_pollution, dpt_shell_packer_plus_cn_th_md5_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：libdpt 壳（packer_hits=[libdpt]）加密 dex 主体，静态仅具 manifest/权限与壳外字符串可见性。
- **落盘二进制精确校验**：`SHA-256 = ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__ba43c41c76.apk)

**实证复核摘要**：GoldFactory 仿冒智利 SKY Airline 的 DPT 加壳样本，实测 a11y 服务、SYSTEM_ALERT_WINDOW、短信/通讯录面与 login 串，分类可维持银行覆盖窃密；但凭据 UI 证据仅单一 login 串且无内置覆盖资产，isAccessibilityTool 伪造等细节无法静态复核，证据宜按实测收窄。

**本地磁盘实测证据锚点**：
- packer_hits=[libdpt]；a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 及 READ/RECEIVE/SEND_SMS、QUERY_ALL_PACKAGES、READ_CONTACTS、WRITE_SETTINGS
- ui_pwd_hits 仅 login 且 html_assets 为空，伪造登录页无静态实证（cert_files 仅见 META-INF/1CBB1730.RSA）

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 与 page-tagger 列为可解层，但 libdpt 加壳与空 html_assets 使两层均不成立
- ui_pwd_hits 仅 login、无 cvv，银行覆盖层 UI 证据弱于同批 eGOVph 样本
- isAccessibilityTool 伪造与 Manifest 属性污染在 ground_truth 无实测对应，DPT 壳下不可静态复核
<!-- CLAUDE_AUDIT_END -->
