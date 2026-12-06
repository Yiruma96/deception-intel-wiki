---
title: "[sample] Android_Ztorg_EmailService_PrivacyProtection_SysDefIcon_9ecd82dd（Ztorg远端插件木马EmailService：应用名与无障碍名Privacy protection矛盾+借系统默认机器人图标+冷启动无UI自毁加载远端半透明诱导遮罩）"
category: 密码框诱导
platform: Android/APK
family: Ztorg-Plugin
sha256: 9ecd82dd6b67d60bd9bce8ef32759a456faeb88586f46cbaabbbac7353df105a
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ztorg__9ecd82dd6b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Ztorg__9ecd82dd6b"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_hijack
  - android_remote_plugin_overlay_loader
coercion_mechanisms:
  - privacy_protection_altruistic_overlay_lure
  - system_default_android_icon_disguise
evasion_techniques:
  - app_name_emailservice_vs_a11y_privacy_contradiction
  - zero_ui_cold_start_finish_remote_reflection_trigger
  - generic_android_self_signed_cert
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Rilide与OkoBot与PDF_Identity_Verifier浏览器DOM遮罩夺权.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_Ztorg_EmailService_PrivacyProtection_SysDefIcon_9ecd82dd（Ztorg远端插件木马EmailService：应用名与无障碍名Privacy protection矛盾+借系统默认机器人图标+冷启动无UI自毁加载远端半透明诱导遮罩）

> **一句话画像**：`Ztorg` 远端插件化诱导实样（`com.server.full.upon`，38 项权限）：桌面伪装为 **`EmailService`** 并直接引用系统默认机器人图标 `@android:drawable/sym_def_app_icon` 冒充原生邮件组件，无障碍服务却起名为毫无关联的 **`Privacy protection`**；冷启动无 UI 首页直接 `finish()` 静默初始化远端插件，由插件反射拉起系统无障碍设置并叠压整屏半透明“保护隐私”引导遮罩窃取全窗口内容。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9ecd82dd6b67d60bd9bce8ef32759a456faeb88586f46cbaabbbac7353df105a` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Ztorg-Plugin` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `com.server.full.upon` / `EmailService` / `SDK 21` |
| 权限数 / 无障碍 / 设备管理 / VPN | `38` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: android, Organizational Unit: android, Organization: android, Country: US` |
| DEX 高危原语命中 | `dynamic_dex_loader` |
| 本地 APK 实体路径 | [Ztorg__9ecd82dd6b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ztorg__9ecd82dd6b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ztorg__9ecd82dd6b.apk`) |
| 本地 UTG/静态审计目录 | [Ztorg__9ecd82dd6b](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Ztorg__9ecd82dd6b) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Ztorg__9ecd82dd6b/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Rilide与OkoBot与PDF_Identity_Verifier浏览器DOM遮罩夺权]] |

## 2. 实际攻击手法与静态逆向实证

- **系统默认图标 + 身份分裂 + 远端插件反射引导**：常规静态分析在主包中看不到引导页布局与文案，直到远端插件落地反射后才在设置页上方呈现“保护隐私”半透明遮罩，验证了“静态清单身份矛盾 + 动态遮罩打标”联动检测的价值。
- **38 项高危权限 + `DexClassLoader`**：远端插件可在获权后动态扩展任意凭据窃取或短信扣费模块。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_remote_plugin_overlay_loader`
  - 诱导/胁迫机制：`privacy_protection_altruistic_overlay_lure, system_default_android_icon_disguise`
  - 规避与对抗特征：`app_name_emailservice_vs_a11y_privacy_contradiction, zero_ui_cold_start_finish_remote_reflection_trigger, generic_android_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「桌面名 `EmailService` vs 无障碍名 `Privacy protection` 语义背离」+「直接复用系统默认图标 `sym_def_app_icon`」+「冷启动无 UI 入口结合 `DexClassLoader`」。
  - **HSDR（高敏行为识别）**：拦截远端下载插件经反射跳转无障碍设置并叠加整屏半透明遮罩。
  - **page-tagger / 3B-Agent**：在“保护隐私”半透明遮罩覆盖系统设置页瞬间阻断诱导。
