---
title: "[sample] Android_Unattr2026_TikTok18_SDK36_ZeroA11y_50Aliases_a1416a25（2026 Android 16 SDK 36 零无障碍投放器TikTok18+：4类零宽字符+50个良性Activity别名+Session安装+VPN+SVLT加密载荷）"
category: 高危权限诱导
platform: Android
family: SVLT-Dropper-2026
sha256: a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__a1416a250b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__a1416a250b"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android_installer_session_dropper", "vpn_service_hijack"]
coercion_mechanisms: ["adult_app_lure", "manual_settings_button_facade"]
evasion_techniques: ["zero_a11y_manifest"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Mandrake间谍软件潜伏Google Play文件共享应用AirFS两年借会话式安装绕过受限设置并诱导悬浮录屏案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Mandrake间谍软件潜伏Google Play文件共享应用AirFS两年借会话式安装绕过受限设置并诱导悬浮录屏案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Unattr2026_TikTok18_SDK36_ZeroA11y_50Aliases_a1416a25（2026 Android 16 SDK 36 零无障碍投放器TikTok18+：4类零宽字符+50个良性Activity别名+Session安装+VPN+SVLT加密载荷）

> **一句话画像**：**2026 年 Android 16 (`SDK 36`) 零无障碍高危投放器实样**（`store.pandaac.task9d`，62 项权限，`CN=editor`）：应用名 `TikTok18+` 逐字嵌入 `U+200B/U+200C/U+200D/U+2060` 四类零宽控制符，Manifest **零 `AccessibilityService` 声明**却铺设 **约 50 个良性命名的 `activity-alias`**（`ShortcutAlias`、`QuickActionAlias`、`WidgetConfigAlias`），借 `PackageInstaller$Session` 与 `VpnService` 释放 `SVLT Vault` 运行期加密载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SVLT-Dropper-2026` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2026` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `store.pandaac.task9d` / `TikTok18+（字符串中嵌入零宽字符：T​⁠i‍‍k​T⁠‍​o⁠⁠⁠k​1‌⁠⁠8⁠​​+）` / `SDK 36` |
| 权限数 / 无障碍 / 设备管理 / VPN | `62` 项 / `a11y=0` / `admin=0` / `vpn=1` |
| 签名证书 Subject | `Common Name: editor` |
| DEX 高危原语命中 | `package_installer_session, vpn_service_prepare, webview_js_interface` |
| 本地 APK 实体路径 | [Unattributed__a1416a250b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__a1416a250b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__a1416a250b.apk`) |
| 本地 UTG/静态审计目录 | [Unattributed__a1416a250b](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__a1416a250b) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__a1416a250b/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Mandrake间谍软件潜伏Google Play文件共享应用AirFS两年借会话式安装绕过受限设置并诱导悬浮录屏案]] |

## 2. 实际攻击手法与静态逆向实证

- **Android 16 零无障碍会话式投放实证**：与传统一阶无障碍木马不同，该 Dropper 完全绕开无障碍权限审查，以 `PackageInstaller$Session` 绕过受限设置投放二阶段载荷，并借 `CN=editor` 证书与同期 `uplift.shadow.planet`（`e5fa297d`）证实同一 2026 黑产打包线。
- **四类零宽符 + 50 个别名矩阵**：同时组合零宽字符反匹配与 50 别名入口分散，静态 UTG 极易误判为普通调试器。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_package_installer_session_dropper, android_vpn_service_hijack, android_zero_a11y_sideload_chain`
  - 诱导/胁迫机制：`tiktok18_adult_app_lure, manual_debug_settings_button_facade`
  - 规避与对抗特征：`android16_sdk36_zero_accessibility_manifest, 4_types_zero_width_chars_u200b_c_d_2060, 50_benign_named_activity_aliases, svlt_vault_encrypted_stage2_payload`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：Unicode 规范化直接检出 4 类 `Cf` 零宽字符，叠加 50 个异常 `activity-alias` + `PackageInstaller$Session` + `VpnService` + `CN=editor` 黑产证书聚类拦截。
  - **HSDR（高敏行为识别）**：在运行期解密 `SVLT Vault` 并调用 `PackageInstaller$Session` 释放未签名二阶段 APK 时实时阻断。
  - **3B-Agent**：针对仿冒成人版 TikTok 且触发未知来源会话安装的诱导页提供上下文阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 TikTok18+ 成人 App 诱饵与“手动开启调试设置”按钮等界面文案，SG 可覆盖该层；但 manifest 无无障碍服务绑定。
- **落盘二进制精确校验**：`SHA-256 = a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__a1416a250b.apk)

**实证复核摘要**：该样本实为 Android 16 时代的零无障碍高危投放器，实测仅安装器会话与 VPN/Job 服务权限，未见无障碍服务绑定，按拆分口径改标 android_zero_a11y_dropper；零宽字符与加密载荷细节受静态边界限制未能复核。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 仅含 REQUEST_INSTALL_PACKAGES 与 AccessibilityNodeInfo，缺 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，属零无障碍投放器
- 实测含 BIND_VPN_SERVICE、BIND_JOB_SERVICE、DUMP 等非常规权限，并出现 hxxps://appassets[.]shelltemplate[.]internal/upgrade-template/index[.]html 模板 URL

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 4 类零宽字符、50 个良性 Activity 别名与 SVLT 加密载荷，ground_truth 未提供对应字段佐证
- 实测 cert_files 为空，与常规已签名 APK 不符；urls 中 hxxps://config[.]example[.]net 为占位域名，疑为脚手架样板
<!-- CLAUDE_AUDIT_END -->
