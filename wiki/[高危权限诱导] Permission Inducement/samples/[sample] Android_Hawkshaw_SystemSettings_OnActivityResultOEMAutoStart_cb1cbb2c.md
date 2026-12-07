---
title: "[sample] Android_Hawkshaw_SystemSettings_OnActivityResultOEMAutoStart_cb1cbb2c（Hawkshaw仿System Settings：onActivityResult五连环回调含厂商自启动页+零描述无障碍键录+获权隐标）"
category: 高危权限诱导
platform: Android
family: Hawkshaw
sha256: cb1cbb2cadb2f265b38fae9bad0d622cdf4d7c071924a0346679fb3decafa95c
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\hawkshaw__cb1cbb2cad.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\hawkshaw__cb1cbb2cad"
source_pool: Pool03_StaticOnly
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Hawkshaw_SystemSettings_OnActivityResultOEMAutoStart_cb1cbb2c（Hawkshaw仿System Settings：onActivityResult五连环回调含厂商自启动页+零描述无障碍键录+获权隐标）

> **一句话画像**：直接冒用 **`System Settings`** 名称的 `Hawkshaw` 变体实样（`me.bladpanel`，36 项权限，`Android Debug` 证书）：利用 `onActivityResult` 回调驱动**忽略电池优化 → 无障碍键录 → 录屏 → 设备管理器 → 厂商自启动白名单**五连环强制流转，刻意省略 `android:description` 使无障碍列表空白无告警说明，并在 `Settings.Secure` 确认激活后立即隐藏桌面图标。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `cb1cbb2cadb2f265b38fae9bad0d622cdf4d7c071924a0346679fb3decafa95c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Hawkshaw` |
| 样本来源池 / 年份 / 静态可见性 | `Pool03_StaticOnly` / `2021` / `clear` |
| 包名 / 显示名 / TargetSDK | `me.bladpanel` / `System Settings` / `SDK 21` |
| 权限数 / 无障碍 / 设备管理 / VPN | `36` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android Debug, Organization: Android, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_text, device_admin_lock, device_admin_reset_pwd, device_admin_wipe, keyguard_pin_check, mediaprojection_capture, package_installer_session, virtual_display` |
| 本地 APK 实体路径 | [hawkshaw__cb1cbb2cad.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__cb1cbb2cad.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__cb1cbb2cad.apk`) |
| 本地 UTG/静态审计目录 | [hawkshaw__cb1cbb2cad](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/hawkshaw__cb1cbb2cad) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/hawkshaw__cb1cbb2cad/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **`onActivityResult` 同步接力逼权机制**：每结束一个系统授权页即刻在回调中拉起下一高危设置页，同时覆盖国产/国际主流 OEM 厂商后台自启动白名单页面保证长期驻留。
- **双 `System Settings` 命名 + 零描述**：桌面标签与无障碍服务标签同取 `System Settings` 且不配描述，DEX 同时具备 `virtual_display` 与 `device_admin_wipe` 能力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_mediaprojection_capture, android_virtual_display_hijack`
  - 诱导/胁迫机制：`system_settings_exact_label_impersonation, onactivityresult_5_step_permission_chain_with_oem_autostart`
  - 规避与对抗特征：`omitted_a11y_description_blank_entry, post_grant_launcher_icon_hide, android_debug_signing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接拦截 `Android Debug` 证书 + 非系统包名 `me.bladpanel` 却自称 `System Settings` 且含 `wipeData`/`createVirtualDisplay`。
  - **HSDR（高敏行为识别）**：阻断 `onActivityResult` 连续拉起 4 个以上系统权限页并在获权后立即禁用桌面图标（`setComponentEnabledSetting`）。
  - **page-tagger / 3B-Agent**：在系统无障碍页对非系统分区的 `System Settings` 裸条目弹出醒目仿冒警告。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,916,548 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = cb1cbb2cadb2f265b38fae9bad0d622cdf4d7c071924a0346679fb3decafa95c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__cb1cbb2cad.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,916,548 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PACKAGE_USAGE_STATS, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,916,548 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
