---
title: "[sample] APT_SpyC23_PUAInvisibleAliasPrivacyCenter_2ed77be5（APT-C-23中东间谍SpyC23：Settings/PureTalk三重错位+别名植入不可见字符U+FFF8+Privacy Center偷USSD）"
category: APT攻击
platform: Android
family: SpyC23-APT-C-23
sha256: 2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyC23__2ed77be505.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyC23__2ed77be505"
source_pool: Pool03_StaticOnly
package_name: "com.puretalk"
year: 2020
target_sdk: 22
permission_count: 32
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_SpyC23_PUAInvisibleAliasPrivacyCenter_2ed77be5（APT-C-23中东间谍SpyC23：Settings/PureTalk三重错位+别名植入不可见字符U+FFF8+Privacy Center偷USSD）

> **一句话画像**：中东 **Arid Viper（APT-C-23）** `SpyC23` 32 权限实样（`com.puretalk`）：构造 `app_name=Settings`、桌面别名 `PureTalk`、无障碍 `Privacy Center` 三重身份错位，并在 `Extra`/`Extra_Non_Trans` 别名标签中植入 **不可见控制符 `\uFFF8`** 隐身桌面入口，前台借不可跳过隐私向导连环索取录屏、通知与自启动权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `SpyC23-APT-C-23` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.puretalk` / `2020` / `SDK 22` / `32 项` |
| 桌面显示名 / 无障碍列表服务名 | `Settings（启用别名 net.axel.app.Launcher 显示为 PureTalk）` / `Privacy Center` |
| 签名证书主题（APK 深度解析） | `Email Address: lorenz@londatiga.net, Common Name: Lorensius W. L. T, Organizational Unit: AndroidDev, Organization: Londatiga, Locality: Bandung, State/Province` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `6,162,169` 字节 |
| 本地 APK 实体路径 | [SpyC23__2ed77be505.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__2ed77be505.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__2ed77be505.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/SpyC23__2ed77be505/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyC23__2ed77be505`) |
| 挂载主事件档案 | [[[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号]] |

## 2. 实际攻击手法与静态逆向实证

- **不可见 `U+FFF8` 别名 + 远端触发无障碍实证**：再次验证 `SG` 不可见/零宽/私用区字符扫描对国家级移动 APT 的高命中率。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：三重身份错位：app_name=Settings、启用启动别名 label=PureTalk、另两个别名 Extra/Extra_Non_Trans 的 label 引用 sys_name，其值为不可见字符 \ufff8；无障碍服务 android:label=Privacy Center 且 serviceconfig.xml 完全没有 android:descripti
- **核心申请链摘要**：该应用以‘Settings/PureTalk’伪装、用‘Privacy Center’标签且无说明的全量监听无障碍服务潜伏，自身代码不做无障碍引导（引导疑由远端推送驱动），可见的强引导页面是针对录屏/通知监听/应用详情/自启动的不可跳过‘隐私权限向导’，并在获权后自动点击系统按钮、屏蔽话费 USSD 弹窗。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_invisible_pua_alias_spyware, android_non_skippable_privacy_wizard`
  - 诱导/胁迫机制：`forced_privacy_wizard_screen_notif_autostart, remote_push_a11y_trigger_and_ussd_block`
  - 规避与对抗特征：`unicode_ufff8_invisible_pua_alias_labels, triple_identity_settings_puretalk_privacy_center`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 3,589,596 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__2ed77be505.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 3,589,596 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 3,589,596 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
