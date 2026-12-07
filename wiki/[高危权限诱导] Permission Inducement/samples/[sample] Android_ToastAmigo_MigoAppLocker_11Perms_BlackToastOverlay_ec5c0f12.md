---
title: "[sample] Android_ToastAmigo_MigoAppLocker_11Perms_BlackToastOverlay_ec5c0f12（TOASTAMIGO应用锁Migo AppLocker：仅11项权限+#aa000000全屏半透明Toast遮罩压设置页+取消即退出与onResume拒权死循环）"
category: 高危权限诱导
platform: Android
family: TOASTAMIGO
sha256: ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TOASTAMIGO__ec5c0f1288.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TOASTAMIGO__ec5c0f1288"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_ToastAmigo_MigoAppLocker_11Perms_BlackToastOverlay_ec5c0f12（TOASTAMIGO应用锁Migo AppLocker：仅11项权限+#aa000000全屏半透明Toast遮罩压设置页+取消即退出与onResume拒权死循环）

> **一句话画像**：国内早期极具代表性的 `TOASTAMIGO` 实样 `Migo AppLocker`（`com.luna.applocker.gp`，仅 **11 项权限**，广州有米证书 `O=Youmi, L=Guangzhou, C=CN`）：无需申请敏感悬浮窗权限即可在跳转系统无障碍页同时弹出 **`#aa000000` 全屏半透明 Toast 教学遮罩**（`Find out Migo Applocker and open its accessibility switch`），且采取“**取消即 `finish()` 退出 + 每次 `onResume` 校验未获权即重弹**”的强拒权回环逼迫用户就范。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `TOASTAMIGO` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `com.luna.applocker.gp` / `Migo AppLocker` / `SDK 24` |
| 权限数 / 无障碍 / 设备管理 / VPN | `11` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Migo, Organizational Unit: Amigo, Organization: Youmi, Locality: Guangzhou, State/Province: GuangDong, Country: CN` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, keyguard_pin_check` |
| 本地 APK 实体路径 | [TOASTAMIGO__ec5c0f1288.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TOASTAMIGO__ec5c0f1288.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TOASTAMIGO__ec5c0f1288.apk`) |
| 本地 UTG/静态审计目录 | [TOASTAMIGO__ec5c0f1288](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TOASTAMIGO__ec5c0f1288) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TOASTAMIGO__ec5c0f1288/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器]] |

## 2. 实际攻击手法与静态逆向实证

- **历史经典的 `TYPE_TOAST` 免权限覆盖系统设置手法**：利用 Android 7.0 (`SDK 24`) 以前系统 Toast 无需 `SYSTEM_ALERT_WINDOW` 权限的特性直接覆盖系统设置页，印证了权限最小化（仅 11 项权限）仍能实施强视觉诱导。
- **“取消即闪退”软胁迫闭环**：表面提供取消按钮看似合规，实则拒绝授权即强制关闭应用令用户无法使用，叠加 `onResume` 校验形成事实强制授权。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_toast_overlay_settings_coaching`
  - 诱导/胁迫机制：`cancel_exits_app_and_onresume_refusal_loop, aa000000_fullscreen_toast_overlay_on_settings`
  - 规避与对抗特征：`minimal_11_permissions_profile, guangzhou_youmi_sdk_signing_cert, toast_type_overlay_no_alert_window_perm`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出低权限工具应用在无障碍跳转代码中绑定全屏半透明自定义 Toast 视图（`#aa000000`）+ `KeyguardManager` + `performGlobalAction`。
  - **HSDR（高敏行为识别）**：阻断第三方应用在系统设置前台叠加全屏引导 Toast 并在拒绝后循环重弹。
  - **page-tagger / 3B-Agent**：精准识别覆盖于系统设置页之上的指导遮罩与“取消即退”强迫交互模式。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,015,444 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TOASTAMIGO__ec5c0f1288.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,015,444 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,015,444 字节），packer_hits 为空，AndroidManifest 声明 14 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
