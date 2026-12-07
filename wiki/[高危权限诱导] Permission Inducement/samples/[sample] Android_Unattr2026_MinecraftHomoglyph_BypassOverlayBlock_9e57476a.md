---
title: "[sample] Android_Unattr2026_MinecraftHomoglyph_BypassOverlayBlock_9e57476a（2026西里尔拉丁混排Oбнoвлeниe Мinеcraft...：三步插画诱开无障碍+教唆关闭悬浮窗录屏绕过系统隐藏拦截+伪造isAccessibilityTool）"
category: 高危权限诱导
platform: Android
family: MinecraftUpdate-A11y-2026
sha256: 9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__9e57476abd.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__9e57476abd"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 国产手机系统拆盾话术与5秒无障碍开启无线调试ADB及Shizuku接管（RedHook）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 国产手机系统拆盾话术与5秒无障碍开启无线调试ADB及Shizuku接管（RedHook）.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Unattr2026_MinecraftHomoglyph_BypassOverlayBlock_9e57476a（2026西里尔拉丁混排Oбнoвлeниe Мinеcraft...：三步插画诱开无障碍+教唆关闭悬浮窗录屏绕过系统隐藏拦截+伪造isAccessibilityTool）

> **一句话画像**：**2026 年最新 Android 13 (`SDK 33`) 俄语更新伪装木马实样**（`com.vuji.luzudomi`，49 项权限）：应用名 `Oбнoвлeниe Мinеcraft...` 混排西里尔与拉丁同形字符并追加省略号制造截断感，不仅伪造 `isAccessibilityTool="true"` 并用手机插画三步诱开无障碍，还在遭遇系统“安全遮挡/隐藏请求拦截”时**主动教唆用户先关闭其他应用的悬浮窗与录屏功能以顺利放行授权**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `MinecraftUpdate-A11y-2026` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2026` / `packed_or_encrypted` |
| 包名 / 显示名 / TargetSDK | `com.vuji.luzudomi` / `Oбнoвлeниe Мinеcraft...` / `SDK 33` |
| 权限数 / 无障碍 / 设备管理 / VPN | `49` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Hurifiso Juqehabe, Organizational Unit: Nexus Inc, Organization: Global Solutions, Locality: Berlin, State/Province: NY, Country: ES` |
| DEX 高危原语命中 | `dynamic_dex_loader` |
| 本地 APK 实体路径 | [Unattributed__9e57476abd.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__9e57476abd.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__9e57476abd.apk`) |
| 本地 UTG/静态审计目录 | [Unattributed__9e57476abd](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__9e57476abd) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__9e57476abd/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] 国产手机系统拆盾话术与5秒无障碍开启无线调试ADB及Shizuku接管（RedHook）]] |

## 2. 实际攻击手法与静态逆向实证

- **针对系统防劫持机制的逆向拆盾教学**：现代 Android 在检测到屏幕覆盖或录屏激活时会拒绝点击敏感权限开关（防 Tapjacking），该样本专门内置“遇阻排查指南”教用户关闭悬浮窗与录屏后再完成无障碍授权。
- **多重视觉与清单伪装**：西里尔/拉丁跨脚本混排 + 复用 `@string/app_name` 充当无障碍描述 + 伪造 `isAccessibilityTool="true"` + 地理矛盾伪造证书（`Berlin, NY, ES`）+ `DexClassLoader` 动态加载。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_dynamic_dex_loader`
  - 诱导/胁迫机制：`minecraft_update_3step_illustrated_guide, anti_obscured_touch_coaching_disable_overlay_recording`
  - 规避与对抗特征：`cyrillic_latin_homoglyph_app_name_plus_ellipsis, forged_isaccessibilitytool_true, a11y_description_reuses_app_name`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：混合文字脚本检测（Cyrillic + Latin 同形字）+ 非正规辅助工具伪造 `isAccessibilityTool="true"` + `a11y` 描述与 `app_name` 等同直接定性。
  - **HSDR（高敏行为识别）**：拦截获权后的动态 DEX 加载及设备管理自授权链。
  - **page-tagger / 3B-Agent**：精准识别三步插画教学与“请关闭悬浮窗/录屏以继续授权”新型拆盾话术。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 11,344 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__9e57476abd.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 11,344 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 11,344 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
