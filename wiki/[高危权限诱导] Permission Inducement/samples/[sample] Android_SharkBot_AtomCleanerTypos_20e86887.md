---
title: "[sample] Android_SharkBot_AtomCleanerTypos_20e86887（SharkBot假杀毒清理Atom Clean-Booster：单按钮Grant Now+多处错拼反警告描述+伪Google签名）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: 20e8688726e843e9119b33be88ef642cb646f1163dce4109b8b8a2c792b5f9fc
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SharkBot__20e8688726.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__20e8688726"
source_pool: Pool02_UTG_NoA11y
package_name: "com.abbondioendrizzi.tools.supercleaner"
year: 2022
target_sdk: 30
permission_count: 32
attack_surface:
  - android_cleaner_grant_now_overlay_guide
  - android_ats_auto_transfer_trojan
coercion_mechanisms:
  - run_virus_scan_single_button_grant_now
  - description_preemptive_warning_dismissal
evasion_techniques:
  - mismatched_clean_master_text_and_typos_accessiblility_warinings
  - forged_google_inc_cert_sdk30
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_SharkBot_AtomCleanerTypos_20e86887（SharkBot假杀毒清理Atom Clean-Booster：单按钮Grant Now+多处错拼反警告描述+伪Google签名）

> **一句话画像**：伪造 `O=Google Inc.` 证书的 32 权限 `SharkBot` 实样（`com.abbondioendrizzi.tools.supercleaner` / `Atom Clean-Booster, Antivirus`）：按需弹出仅含 `Grant Now` 单按钮的扫描提示，跳设置页后立即压上引导浮层，并在无障碍描述中残留移植自 `Clean master` 的错拼文案（`Accessiblility` / `warinings` / `tollowing` / `orther`）预先安抚用户忽略系统警告。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `20e8688726e843e9119b33be88ef642cb646f1163dce4109b8b8a2c792b5f9fc` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SharkBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.abbondioendrizzi.tools.supercleaner` / `2022` / `SDK 30` / `32 项` |
| 桌面显示名 / 无障碍列表服务名 | `Atom Clean-Booster, Antivirus` / `Atom Clean-Booster, Antivirus` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `14,149,370` 字节 |
| 本地 APK 实体路径 | [SharkBot__20e8688726.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SharkBot__20e8688726.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SharkBot__20e8688726.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__20e8688726/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__20e8688726`) |
| 挂载主事件档案 | [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |

## 2. 实际攻击手法与静态逆向实证

- **跨样本拼凑移植错拼指纹**：与 Wave 19 `SharkBot` 样本出现完全相同的 `Accessiblility`/`warinings` 拼错模板，同时验证“按需触发 + 清理马甲 + ATS 自动转账”特征。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍描述内自称 Clean master 与桌面名 Atom Clean-Booster 不一致；文案含多处拼写错误(Accessiblility/warinings/tollowing/orther)疑为拼凑移植；描述内嵌换行与空行分段；未设置 android:isAccessibilityTool 却以‘You will have to accept Android 
- **核心申请链摘要**：清理工具外壳在用户点击功能后弹出仅含 Grant Now 单按钮的原生弹窗，以‘运行病毒扫描’名义跳转系统无障碍设置并随即压入‘Find Atom Clean-Booster, Antivirus and grant accessibility permission’引导页，同时在无障碍描述中预先安抚用户忽视系统警告。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_UTILITY_CLEANER_DISGUISE, LURE_DISMISS_SYSTEM_WARNING, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_cleaner_grant_now_overlay_guide, android_ats_auto_transfer_trojan`
  - 诱导/胁迫机制：`run_virus_scan_single_button_grant_now, description_preemptive_warning_dismissal`
  - 规避与对抗特征：`mismatched_clean_master_text_and_typos_accessiblility_warinings, forged_google_inc_cert_sdk30`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
