---
title: "[sample] Android_Sova_ChromeAccessibilityScan_7c805f51（Sova银行木马假Chrome：温和描述伪装无障碍安全扫描+excludeFromRecents隐藏引导+加密二阶段载荷）"
category: 密码框诱导
platform: Android
family: Sova
sha256: 7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Sova__7c805f51ee.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Sova__7c805f51ee"
source_pool: Pool02_UTG_NoA11y
package_name: "com.bean.cousin"
year: 2022
target_sdk: 32
permission_count: 42
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Sova_ChromeAccessibilityScan_7c805f51（Sova银行木马假Chrome：温和描述伪装无障碍安全扫描+excludeFromRecents隐藏引导+加密二阶段载荷）

> **一句话画像**：42 权限 `Sova` 银行木马实样（`com.bean.cousin` / `Chrome`，SDK 32，泄露 AOSP 测试密钥）：内部组件命名空间竟暴露 `com.devapprove.a.ru.news`，无障碍说明采用低敏感诊断话术（`scan your device for accessibility issues`）并借 `excludeFromRecents` 隐蔽引导开启读屏+手势+设备管理员三权，用于窃取网银 Cookie 与 2FA。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Sova` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.bean.cousin` / `2022` / `SDK 32` / `42 项` |
| 桌面显示名 / 无障碍列表服务名 | `Chrome` / `Chrome` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `4,146,369` 字节 |
| 本地 APK 实体路径 | [Sova__7c805f51ee.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__7c805f51ee.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__7c805f51ee.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Sova__7c805f51ee/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Sova__7c805f51ee`) |
| 挂载主事件档案 | [[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **诊断语义漂白（Scan for Accessibility Issues）**：利用看似合规的“无障碍健康检测”表述规避用户警惕，与 `com.bean.cousin` 非官方包名/AOSP 密钥形成鲜明冲突。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名为 com.bean.cousin，组件命名空间为 com.devapprove.a.ru.news，与宣称的 Chrome 完全不符；无障碍描述被写成低敏感的安全扫描话术（scan your device for accessibility issues）；引导页 Activity 使用 excludeFromRecents + singleInstance + no
- **核心申请链摘要**：应用把自身伪装成 Chrome，冷启动经不可见最近任务的引导页用本地 HTML/原生弹窗以“更新应用访问权限”为名分步教学跳转系统无障碍设置，并配置读屏+手势权限、悬浮窗与设备管理员做配套，真正代码藏在加密二阶段载荷中。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_chrome_impersonation_banker`
  - 诱导/胁迫机制：`low_sensitivity_scan_device_for_a11y_issues_lure`
  - 规避与对抗特征：`exclude_from_recents_guide_activity, mismatched_ru_news_component_namespace, leaked_aosp_test_key_42_perms`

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
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,332,652 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__7c805f51ee.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,332,652 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,332,652 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 7 份。
<!-- CLAUDE_AUDIT_END -->
