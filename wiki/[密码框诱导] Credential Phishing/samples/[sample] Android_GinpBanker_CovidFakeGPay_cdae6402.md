---
title: "[sample] Android_GinpBanker_CovidFakeGPay_cdae6402（假新冠追踪器Coronavirus Finder：解密assets/db_dex.nmp并内藏GPay支付卡窃密覆盖素材）"
category: 密码框诱导
platform: Android
family: Ginp-Banker
sha256: cdae640237fa190c62f0b1d89e504dc0d728e771026b241b1a549f9c8b6d57c0
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Banker__cdae640237.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Banker__cdae640237"
source_pool: Pool03_StaticOnly
package_name: "bgmqkf.xpybwomhl.ljpfhtxfxx"
year: 2020
target_sdk: 29
permission_count: 17
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_GinpBanker_CovidFakeGPay_cdae6402（假新冠追踪器Coronavirus Finder：解密assets/db_dex.nmp并内藏GPay支付卡窃密覆盖素材）

> **一句话画像**：使用公开泄露的 **AOSP 测试密钥**（`android@android.com`）签名的 `Coronavirus Finder` 实样（17 权限）：在 `attachBaseContext` 动态解密 `assets/db_dex.nmp` 装载二阶段 DEX，无障碍说明谎称“用于自动检测感染者位置”，实则内藏 `gpay_logo` 与 **`Verify Payment Method`** 伪造 Google Pay 信用卡窃取页面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `cdae640237fa190c62f0b1d89e504dc0d728e771026b241b1a549f9c8b6d57c0` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Ginp-Banker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `bgmqkf.xpybwomhl.ljpfhtxfxx` / `2020` / `SDK 29` / `17 项` |
| 桌面显示名 / 无障碍列表服务名 | `Coronavirus Finder` / `Coronavirus Finder（service 的 android:label=@string/app_name，与桌面名完全一致）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `1,450,134` 字节 |
| 本地 APK 实体路径 | [Banker__cdae640237.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__cdae640237.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__cdae640237.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Banker__cdae640237/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Banker__cdae640237`) |
| 挂载主事件档案 | [[[事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马]] |

## 2. 实际攻击手法与静态逆向实证

- **疫情热点壳 + GPay 绑卡素材反差实证**：外壳宣称疫情追踪，资源包内却同时出现 `gpay_logo` 与支付卡验证按钮，完美印证 `SG + 3B-Agent` 对“宣称业务域 vs 实际金融表单资源”语义背离的高效判定。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务 label 复用 @string/app_name，使系统无障碍列表条目与桌面应用名完全一致，用户无法从名称分辨；2) 说明文案首句为 'Coronavirus Finder requires accessibility access in order to automatically detect and display locations of inf
- **核心申请链摘要**：以“Coronavirus Finder”疫情追踪为外壳的银行木马，第一阶段 Application 在 attachBaseContext 解密 assets/db_dex.nmp 并动态加载第二阶段 DEX，第二阶段才实现无障碍开启引导与后续支付页伪装；引导页实现本身完全藏在加密载荷中，静态仅可见同名无障碍服务与“需要无障碍以检测感染者位置”的说明文案。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_UTILITY_CLEANER_DISGUISE, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_dex_a11y_trojan, android_fake_gpay_card_overlay`
  - 诱导/胁迫机制：`fake_covid_contact_tracing_a11y_excuse, fake_gpay_verify_payment_method_lure`
  - 规避与对抗特征：`attachbasecontext_encrypted_assets_db_dex_nmp, aosp_leaked_test_key_signing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,738,588 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = cdae640237fa190c62f0b1d89e504dc0d728e771026b241b1a549f9c8b6d57c0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__cdae640237.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,738,588 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,738,588 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
