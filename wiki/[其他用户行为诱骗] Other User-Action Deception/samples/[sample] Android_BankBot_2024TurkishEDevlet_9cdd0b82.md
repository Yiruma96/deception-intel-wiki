---
title: "[sample] Android_BankBot_2024TurkishEDevlet_9cdd0b82（2024 BankBot冒充土耳其国家政务门户e-Devlet Kapısı：服务名伪装Google Play Hizmetleri+无用算术循环反分析）"
category: 密码框诱导
platform: Android
family: BankBot
sha256: 9cdd0b8226d5612ac6ca5be00e013a67a6f1f376cbc8558332a986c5f16b51b0
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__9cdd0b8226.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\BankBot__9cdd0b8226"
source_pool: Pool03_StaticOnly
package_name: "frog.chalk.balance"
year: 2024
target_sdk: 29
permission_count: 22
attack_surface: ["android_a11y_abuse", "sms_otp_theft"]
coercion_mechanisms: ["accessibility_service_enablement", "device_admin_binding"]
evasion_techniques: ["webview_asset_blending", "no_visible_native_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_BankBot_2024TurkishEDevlet_9cdd0b82（2024 BankBot冒充土耳其国家政务门户e-Devlet Kapısı：服务名伪装Google Play Hizmetleri+无用算术循环反分析）

> **一句话画像**：2024 年精准仿冒土耳其国家级电子政务门户 **`e-Devlet Kapısı`** 的 `BankBot` 22 权限加壳实样（`frog.chalk.balance`，泄露 AOSP 测试密钥）：应用名冒充国家政务、无障碍服务却冒充 **`Google Play Hizmetleri`** 且无任何描述，并在 `Application` 内塞入大量无效算术循环对抗动态仿真与反编译，于 `attachBaseContext` 还原二阶段覆盖层。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `9cdd0b8226d5612ac6ca5be00e013a67a6f1f376cbc8558332a986c5f16b51b0` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `BankBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `frog.chalk.balance` / `2024` / `SDK 29` / `22 项` |
| 桌面显示名 / 无障碍列表服务名 | `e-Devlet Kapısı` / `Google Play Hizmetleri` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `3,887,696` 字节 |
| 本地 APK 实体路径 | [BankBot__9cdd0b8226.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__9cdd0b8226.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__9cdd0b8226.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/BankBot__9cdd0b8226/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\BankBot__9cdd0b8226`) |
| 挂载主事件档案 | [[[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡]] |

## 2. 实际攻击手法与静态逆向实证

- **政务马甲 + 谷歌服务名双重割裂 + 无效算术反仿真**：典型 2024 土耳其移动端政务钓鱼-网银盗刷链条样本。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：应用名冒用政府门户、无障碍服务名冒用系统品牌「Google Play Hizmetleri」；android:description 完全缺失以规避用户对用途的怀疑；组件类名使用 bag.beach.arrive 伪包且实现体不在包内（二阶段载荷动态注册）；Application 内大量无效算术循环作反分析填充；设备管理员 Receiver 的 android:label 
- **核心申请链摘要**：冒充土耳其 e-Devlet 政务门户、以「Google Play Hizmetleri」名义注册可读取窗口内容的无障碍服务，其诱导流程整体藏于 attachBaseContext 还原的加密二阶段载荷中，静态不可见。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, COERCE_NO_SKIP_NON_CANCELABLE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_egov_impersonation_packed_banker`
  - 诱导/胁迫机制：`fake_turkey_e_devlet_kapisi_egov_lure`
  - 规避与对抗特征：`attachbasecontext_encrypted_stage2_dummy_math_loops, google_play_hizmetleri_empty_desc_a11y, leaked_aosp_test_key_22_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 未提供可验证的钓鱼登录框或覆盖层页面文本；ui_pwd_hits 均为通用词命中，因此 SG 层不宜作为主判定。
- **落盘二进制精确校验**：`SHA-256 = 9cdd0b8226d5612ac6ca5be00e013a67a6f1f376cbc8558332a986c5f16b51b0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__9cdd0b8226.apk)

**实证复核摘要**：该 APK 为单 dex、无原生库的 Android 应用，实测具备无障碍服务、设备管理员、短信读写与安装包权限，具备后台短信窃取与载荷安装能力；但静态元数据未给出任何可验证的钓鱼密码框或银行覆盖层 UI，故由『密码框诱导』细分为无 UI 的静默窃密/投递器。静态结论仅限元数据、权限与 a11y 边界，加密 stage2 与冒充文案未被 ground_truth 确认。

**本地磁盘实测证据锚点**：
- 实测 APK 3,887,696 字节、946 个条目、仅 classes.dex 单 dex 且无 .so，SHA-256 与 MD 一致（9cdd0b82…f16b51b0）
- manifest 权限含 READ_SMS/RECEIVE_SMS/SEND_SMS/READ_CONTACTS/REQUEST_INSTALL_PACKAGES，a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE 与 AccessibilityService（另有 BIND_DEVICE_ADMIN）

**自查纠偏记录（较旧版报告修正项）**：
- 目录归为『密码框诱导』，但 ground_truth 无任何钓鱼登录框布局/覆盖层资源证据，ui_pwd_hits 仅为 password/login/signin/credential/webview 通用词
- ground_truth 的 html_assets 实为 angular-filemanager、FileBrowser.html、vconsole.js、wxjs.js 等文件管理模板资产，与凭据钓鱼 UI 不符
- MD 节选称 attachBaseContext 加密 stage2 与加壳，但实测 packer_hits 为空、so_files 为空，壳特征未被静态确认
- MD 节选称应用名与服务名冒充 e-Devlet Kapısı / Google Play Hizmetleri，ground_truth 仅给出包名 frog.chalk.balance 与权限清单，未含应用名或服务描述文案
<!-- CLAUDE_AUDIT_END -->
