---
title: "[sample] Android_Unattr2026_TikTok18_SDK36_ZeroA11y_50Aliases_a1416a25（2026 Android 16 SDK 36 零无障碍投放器TikTok18+：4类零宽字符+50个良性Activity别名+Session安装+VPN+SVLT加密载荷）"
category: 高危权限诱导
platform: Android/APK
family: SVLT-Dropper-2026
sha256: a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__a1416a250b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__a1416a250b"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_package_installer_session_dropper
  - android_vpn_service_hijack
  - android_zero_a11y_sideload_chain
coercion_mechanisms:
  - tiktok18_adult_app_lure
  - manual_debug_settings_button_facade
evasion_techniques:
  - android16_sdk36_zero_accessibility_manifest
  - 4_types_zero_width_chars_u200b_c_d_2060
  - 50_benign_named_activity_aliases
  - svlt_vault_encrypted_stage2_payload
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Mandrake间谍软件潜伏Google Play文件共享应用AirFS两年借会话式安装绕过受限设置并诱导悬浮录屏案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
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
