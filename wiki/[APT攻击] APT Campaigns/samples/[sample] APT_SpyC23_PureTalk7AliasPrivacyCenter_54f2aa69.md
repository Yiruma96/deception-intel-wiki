---
title: "[sample] APT_SpyC23_PureTalk7AliasPrivacyCenter_54f2aa69（APT-C-23中东间谍SpyC23：PureTalk/Google Play for Atom 7别名变脸+Privacy Center偷USSD）"
category: APT攻击
platform: Android
family: SpyC23-APT-C-23
sha256: 54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyC23__54f2aa6909.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyC23__54f2aa6909"
source_pool: Pool03_StaticOnly
package_name: "com.puretalk"
year: 2020
target_sdk: 22
permission_count: 33
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_SpyC23_PureTalk7AliasPrivacyCenter_54f2aa69（APT-C-23中东间谍SpyC23：PureTalk/Google Play for Atom 7别名变脸+Privacy Center偷USSD）

> **一句话画像**：中东 **Arid Viper（APT-C-23）** `SpyC23` 33 权限实样（`com.puretalk` / `Google Play services for Atom`）：在 Manifest 预埋 **7 个可动态切换的桌面图标别名**（`Wifi`、`Chrome`、`Play Services`、`Maps`、`Extra` 等），以“聊天功能失效”不可取消恐吓框连环推授通知监听、设备管理员、录屏与名为 **`Privacy Center`** 的无描述无障碍服务，获权后静默点掉撤权框并窃取 USSD 号码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `SpyC23-APT-C-23` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.puretalk` / `2020` / `SDK 22` / `33 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play services for Atom（默认启动器别名实际显示 PureTalk，另有 Wifi/Chrome/Play Services/` / `Privacy Center` |
| 签名证书主题（APK 深度解析） | `Email Address: lorenz@londatiga.net, Common Name: Lorensius W. L. T, Organizational Unit: AndroidDev, Organization: Londatiga, Locality: Bandung, State/Province` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `6,572,852` 字节 |
| 本地 APK 实体路径 | [SpyC23__54f2aa6909.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__54f2aa6909.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__54f2aa6909.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/SpyC23__54f2aa6909/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyC23__54f2aa6909`) |
| 挂载主事件档案 | [[[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号]] |

## 2. 实际攻击手法与静态逆向实证

- **7 重系统级图标动态变脸 + 温和“Privacy Center”伪装**：`SG` 对同包声明超过 3 个冒充主流系统应用图标的 `activity-alias` 具备极高精准度。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务名为 Privacy Center、无 android:description，系统无障碍列表只显示“Privacy Center”，无任何读屏/辅助功能说明；2) 7 个 activity-alias 同名不同图标（Wifi/Chrome/Play Services/Maps/Extra/Extra_Non_Trans/Launcher）配合 setCom
- **核心申请链摘要**：以“Google Play services for Atom / PureTalk 聊天应用”为壳，用一张伪装成普通功能的权限清单配合不可取消的“聊天功能失效”恐吓弹窗，逐项把用户推向通知监听、设备管理员、录屏与无障碍（Privacy Center）等受限授权，获权后靠无障碍服务静默点掉撤权对话框并窃取 USSD 弹窗号码。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_multi_alias_chat_spyware, android_multi_permission_fear_checklist`
  - 诱导/胁迫机制：`chat_feature_broken_non_cancelable_scare_dialog, privacy_center_a11y_anti_revoke_click`
  - 规避与对抗特征：`7_switchable_activity_aliases_wifi_chrome_play_maps, privacy_center_a11y_label_without_description`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 3,589,416 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__54f2aa6909.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 3,589,416 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 3,589,416 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
