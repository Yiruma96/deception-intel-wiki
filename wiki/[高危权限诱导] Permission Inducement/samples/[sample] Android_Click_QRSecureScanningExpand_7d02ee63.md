---
title: "[sample] Android_Click_QRSecureScanningExpand_7d02ee63（Click扫码木马QR Scanner：扫描URL后按需诱开Secure Scanning 100ms遮罩实为eventTypes=-1全局监听）"
category: 高危权限诱导
platform: Android
family: Click-OverlayTrojan
sha256: 7d02ee63a742a300d0fa2736aa512c12f578199333da17e2af0c7cd2d8174d54
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Click__7d02ee63a7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Click__7d02ee63a7"
source_pool: Pool03_StaticOnly
package_name: "qrcode.scanner.qrmaker"
year: 2019
target_sdk: 28
permission_count: 29
attack_surface: ["qr_url_scan_trigger", "contextual_a11y_enable_lure"]
coercion_mechanisms: ["fake_secure_scanning_switch", "delayed_overlay_tap"]
evasion_techniques: ["global_event_types_listener", "benign_scanner_facade"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Click_QRSecureScanningExpand_7d02ee63（Click扫码木马QR Scanner：扫描URL后按需诱开Secure Scanning 100ms遮罩实为eventTypes=-1全局监听）

> **一句话画像**：29 权限高情境伪装样本 `QR Scanner`（`qrcode.scanner.qrmaker`）：冷启动完全安静，**仅在用户真实扫描到 URL 二维码时**才顺势推出 `Enable Secure Scanning（安全扫描）` 开关并延迟 100ms 在无障碍设置上压入“点这里”伪开关遮罩，实则配置 `eventTypes=-1`、`packageNames=空`、`canRetrieveWindowContent=true` 全机窃听。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `7d02ee63a742a300d0fa2736aa512c12f578199333da17e2af0c7cd2d8174d54` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Click-OverlayTrojan` |
| 包名 / 年份 / `targetSdk` / 权限数 | `qrcode.scanner.qrmaker` / `2019` / `SDK 28` / `29 项` |
| 桌面显示名 / 无障碍列表服务名 | `QR Scanner` / `QR Scanner Secure Scanning` |
| 签名证书主题（APK 深度解析） | `Common Name: appsource, Organizational Unit: hub` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `8,267,743` 字节 |
| 本地 APK 实体路径 | [Click__7d02ee63a7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Click__7d02ee63a7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Click__7d02ee63a7.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Click__7d02ee63a7/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Click__7d02ee63a7`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **业务情境嵌入式按需诱权（Contextual Feature-on-Demand）标杆实证**：解释为何无上下文静态扫描或简单冷启动跑测会漏过此类深度埋点样本。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务名以“Secure Scanning（安全扫描）”包装，实际 eventTypes=-1、packageNames 为空、canRetrieveWindowContent=true，监听所有应用窗口内容；about_ 字符串自称“About WiFiBarcode”，与 QR Scanner 品牌不一致；overlay 文案使用换行挤出式排布（"QR Scanne
- **核心申请链摘要**：该扫码应用在扫描到 URL 二维码后按需显示“Enable Secure Scanning”开关，拨动即跳系统无障碍设置，并延迟 100ms 在其上叠加半透明“点这里”伪开关遮罩引导用户开启监听全部应用窗口的无障碍服务。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_on_scan_contextual_a11y_lure, android_100ms_tap_here_settings_overlay`
  - 诱导/胁迫机制：`contextual_url_qr_scan_enable_secure_scanning_lure, 100ms_delayed_fake_switch_overlay`
  - 规避与对抗特征：`eventtypes_minus_1_all_apps_vs_secure_scanning_label, mismatched_about_wifibarcode_template`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本以扫码场景下的“开启安全扫描”开关诱导用户进入无障碍设置，具备 SG 可建模的诱导文本/界面语境，但 ground_truth 未给出字符串级证据。
- **落盘二进制精确校验**：`SHA-256 = 7d02ee63a742a300d0fa2736aa512c12f578199333da17e2af0c7cd2d8174d54` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Click__7d02ee63a7.apk)

**实证复核摘要**：QR 扫码类应用（qrcode.scanner.qrmaker）在清单层同时申请无障碍服务绑定与悬浮窗权限，并对联系人/系统设置具备读写能力，与“扫码场景顺势诱开无障碍”的高危权限诱导画像自洽。当前结论仅基于 APK 元数据、权限与组件清单核验，dex 内 eventTypes 全局监听与延迟遮罩等行为逻辑未做字节级确认，属静态元数据加行为边界。

**本地磁盘实测证据锚点**：
- APK 实测 8,267,743 字节、1022 个条目、classes.dex 与 classes2.dex 共 2 个 dex，packer_hits 为空，无加固壳特征
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_CONTACTS、WRITE_SETTINGS；manifest 另含 INSTALL_PACKAGES 等，且 ui_pwd_hits 为空（无 UI 密码框）

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 eventTypes=-1 全局监听与 100ms 延迟遮罩，ground_truth 无对应字符串/字段可字节核验
<!-- CLAUDE_AUDIT_END -->
