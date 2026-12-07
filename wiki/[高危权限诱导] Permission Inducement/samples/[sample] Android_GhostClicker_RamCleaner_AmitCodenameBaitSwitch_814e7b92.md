---
title: "[sample] Android_GhostClicker_RamCleaner_AmitCodenameBaitSwitch_814e7b92（GhostClicker实样Ram Cleaner：不可取消弹窗用无关人名代号amit掩护无障碍+按钮暗度陈仓跳用量访问页）"
category: 高危权限诱导
platform: Android
family: GhostClicker
sha256: 814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GhostClicker__814e7b92fc.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GhostClicker__814e7b92fc"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_GhostClicker_RamCleaner_AmitCodenameBaitSwitch_814e7b92（GhostClicker实样Ram Cleaner：不可取消弹窗用无关人名代号amit掩护无障碍+按钮暗度陈仓跳用量访问页）

> **一句话画像**：`GhostClicker` 精简实样 `Ram Cleaner`（仅 **13 项权限**，`a11y=1` + `admin=1`，波多黎各占位证书 `CN=chain, O=and, C=PR`）：冷启动即弹不可取消弹窗要求开启代号 **`amit`** 的神秘服务（`"Enable Amit service here"`），但点击 Yes 按钮**暗度陈仓跳转至“用量访问权限”页**，同时在无障碍配置中用与应用毫无关联的人名代号 `amit` 隐匿真实身份并搭配动态 DEX 加载与设备管理。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `GhostClicker` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `clear` |
| 包名 / 显示名 / TargetSDK | `dt.ram.cleaner.speed.booster` / `Ram Cleaner` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `13` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: chain, Organizational Unit: do, Organization: and, Country: PR` |
| DEX 高危原语命中 | `dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地 APK 实体路径 | [GhostClicker__814e7b92fc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__814e7b92fc.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GhostClicker__814e7b92fc.apk`) |
| 本地 UTG/静态审计目录 | [GhostClicker__814e7b92fc](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GhostClicker__814e7b92fc) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GhostClicker__814e7b92fc/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案]] |

## 2. 实际攻击手法与静态逆向实证

- **人名代号命名 + 按钮目标偷换（Bait-and-Switch）**：将无障碍标签设为毫无功能含义的 `amit`，使系统列表与清理应用脱钩；同时对话文案提及开启服务而实际 Intent 指向另一系统权限页，形成多权限混水摸鱼效应。
- **13 权限低噪结构**：以较低权限总数规避基于高权限数量的粗粒度静态评分。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_usage_stats_bait_and_switch, android_device_admin_lock`
  - 诱导/胁迫机制：`non_cancelable_cold_start_dialog, opaque_codename_amit_service_disguise, button_target_bait_and_switch`
  - 规避与对抗特征：`unrelated_human_name_a11y_label_amit, empty_xml_description_app_name_fallback, 13_permissions_compact_profile`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出应用名 `Ram Cleaner` 与无障碍服务名 `amit` 完全脱节、无 XML 说明且携带 `DeviceAdmin` + `DexClassLoader`。
  - **HSDR（高敏行为识别）**：拦截冷启动不可取消弹窗跳向系统用量/无障碍权限并动态加载二阶段广告点击载荷。
  - **page-tagger / 3B-Agent**：发现弹窗中 `Enable Amit service here` 与清理应用上下文及实际跳转系统页的双重语义矛盾。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,301,148 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__814e7b92fc.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,301,148 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,301,148 字节），packer_hits 为空，AndroidManifest 声明 15 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
