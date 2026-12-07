---
title: "[sample] APT_SpyC23_GoogleViolatesPrivacy_540bbe4d（APT-C-23中东间谍SpyC23：以Google侵犯隐私反向话术诱导关Play Protect+自称Google应用逼开Enable Protection）"
category: APT攻击
platform: Android
family: SpyC23-APT-C-23
sha256: 540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyC23__540bbe4d50.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyC23__540bbe4d50"
source_pool: Pool03_StaticOnly
package_name: "com.ashions.apps"
year: 2020
target_sdk: 22
permission_count: 29
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_SpyC23_GoogleViolatesPrivacy_540bbe4d（APT-C-23中东间谍SpyC23：以Google侵犯隐私反向话术诱导关Play Protect+自称Google应用逼开Enable Protection）

> **一句话画像**：中东活跃组织 **Arid Viper（APT-C-23）** `SpyC23` 实样（`com.ashions.apps` / `ANDROID UPDATES`，29 权限）：冷启动 2 秒弹无取消按钮弹窗谎称“Apps Accessibility is a Google App”逼开名为 **`Enable Protection`** 的无描述无障碍服务，同时矛盾地打出 **`Google Violates Privacy`** 反向隐私话术教唆受害者主动关闭 Google Play Protect 防护。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `SpyC23-APT-C-23` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.ashions.apps` / `2020` / `SDK 22` / `29 项` |
| 桌面显示名 / 无障碍列表服务名 | `ANDROID UPDATES` / `Enable Protection` |
| 签名证书主题（APK 深度解析） | `Common Name: Savannah Conner, Organizational Unit: Amanda Waite, Organization: Amanda Waite, Locality: Elize, State/Province: Elize` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `10,750,585` 字节 |
| 本地 APK 实体路径 | [SpyC23__540bbe4d50.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__540bbe4d50.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__540bbe4d50.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/SpyC23__540bbe4d50/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyC23__540bbe4d50`) |
| 挂载主事件档案 | [[[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号]] |

## 2. 实际攻击手法与静态逆向实证

- **“一面冒充 Google，一面指控 Google 侵犯隐私”双重社工实证**：包名 `com.ashions.apps`、桌面名 `ANDROID UPDATES`、服务名 `Enable Protection` 三者完全割裂，反向抹黑系统安全引擎的文案对 `3B-Agent` 语义检测极具辨识力。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行/同形字伪装，但采用：①包名 com.ashions.apps 与 Google 无任何关联却自称 Google 应用；②启动器图标 @drawable/jetpack、label @string/app_end_name（桌面名 ANDROID UPDATES）与无障碍服务标签 Enable Protection 三者不一致；③无障碍服务无 android:d
- **核心申请链摘要**：冷启动 2 秒后自动弹出不可取消、无取消按钮的『Enable Apps Accessibility』原生弹窗，谎称是 Google 应用，点 OK 直接跳系统无障碍页，返回即重弹形成死循环，系统列表中服务名伪装为『Enable Protection』且无能力说明。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_anti_play_protect_social_engineering, android_accessibility_refusal_loop`
  - 诱导/胁迫机制：`google_violates_privacy_reverse_scare_to_disable_play_protect, 2s_delayed_non_cancelable_fake_google_app_dialog`
  - 规避与对抗特征：`three_way_identity_mismatch_android_updates_vs_enable_protection, empty_a11y_capability_description`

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
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,848,496 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyC23__540bbe4d50.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,848,496 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,848,496 字节），packer_hits 为空，AndroidManifest 声明 33 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
