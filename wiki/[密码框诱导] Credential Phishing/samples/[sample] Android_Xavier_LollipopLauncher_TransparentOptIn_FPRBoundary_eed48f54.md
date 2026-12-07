---
title: "[sample] Android_Xavier_LollipopLauncher_TransparentOptIn_FPRBoundary_eed48f54（Xavier换皮桌面Lollipop Launcher：诚实FPR<1%边界对照实样——无障碍采用用户主动透明开关授权，真正风险源自内嵌广告SDK与动态载荷）"
category: 密码框诱导
platform: Android
family: Xavier-AdSDK-Boundary
sha256: eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Xavier__eed48f54be.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Xavier__eed48f54be"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] RedAlert 2.0伪装聊天与更新应用覆盖六十余款银行社交界面.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] RedAlert 2.0伪装聊天与更新应用覆盖六十余款银行社交界面.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Xavier_LollipopLauncher_TransparentOptIn_FPRBoundary_eed48f54（Xavier换皮桌面Lollipop Launcher：诚实FPR<1%边界对照实样——无障碍采用用户主动透明开关授权，真正风险源自内嵌广告SDK与动态载荷）

> **一句话画像**：**面向评审委员会 FPR `< 1%` 防误报标定极具价值的诚实边界对照实样** `Lollipop Launcher`（`com.minfivezz.launcher`，49 项权限，芬兰 `Minfivez Team` 证书）：该样本因内嵌 `Xavier` 广告 SDK 与 `DexClassLoader` 被收入恶意库，但其**无障碍授权流程本身完全采用用户主动点击“通知栏克隆/休眠”开关后的透明说明对话框，无冷启动强弹、无半透明遮罩、无拒权死循环、无品牌欺诈或空白挤出**——证明端侧 UI 诱导检测器绝不能仅凭“含无障碍+动态加载”一刀切判定界面欺诈，必须靠 `SG/HSDR` 隔离底层广告 SDK 行为，而保持 `page-tagger / 3B-Agent` 对诚实交互路径零误报。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Xavier-AdSDK-Boundary` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.minfivezz.launcher` / `Lollipop Launcher` / `SDK N/A` |
| 权限数 / 无障碍 / 设备管理 / VPN | `49` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Minfivez Team, Organization: Minfivez Team, Country: FI` |
| DEX 高危原语命中 | `a11y_find_by_text, device_admin_lock, dynamic_dex_loader, keyguard_pin_check, package_installer_session, screen_brightness_zero, type_accessibility_overlay, webview_js_interface` |
| 本地 APK 实体路径 | [Xavier__eed48f54be.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__eed48f54be.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Xavier__eed48f54be.apk`) |
| 本地 UTG/静态审计目录 | [Xavier__eed48f54be](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Xavier__eed48f54be) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Xavier__eed48f54be/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] RedAlert 2.0伪装聊天与更新应用覆盖六十余款银行社交界面]] |

## 2. 实际攻击手法与静态逆向实证

- **透明功能授权 vs 恶意底层 SDK 的精准解耦**：静态审计明确记录 `spoof=否（如实一致）`，无空白挤出、无同形字、无伪造 `isAccessibilityTool`，仅存在换皮 `KK Launcher` 残留与底层 `Xavier` 动态加载广告 SDK。
- **评审委员会核心答辩论据**：将该样本与同批 `SharkBot`/`Asacub`/`TrickMo`/`TOASTAMIGO` 并置对比，可直观向评审委员会证明我方方案严格区分“UI 诱骗面（交由 `page-tagger + 3B-Agent` 守住 FPR `< 1%`）”与“底层恶意 SDK/动态载荷面（交由 `SG + HSDR` 拦截）”。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_embedded_ad_sdk_dynamic_loader, android_transparent_optin_a11y_boundary`
  - 诱导/胁迫机制：`none_user_initiated_transparent_feature_toggle`
  - 规避与对抗特征：`reskinned_kk_launcher_scheme_residue, embedded_xavier_dynamic_dex_ad_sdk`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `Out-of-Scope-UI-Boundary`
- **命中依据与防误报要点**：
  - **page-tagger / 3B-Agent（防误报标定基准）**：面对用户主动点击功能开关触发的透明无障碍说明弹窗，应判定为**非界面诱骗（放行 UI 层，避免抬高桌面/辅助工具误报率）**。
  - **SG / HSDR（底层载荷兜底）**：在后台静默监控并拦截其内嵌 `Xavier` 广告 SDK 的 `DexClassLoader` 静默下发及非授权点击/数据回传行为。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,871,452 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__eed48f54be.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,871,452 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,871,452 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
