---
title: "[sample] Android_SharkBot_PowerfulCleaner_BlankLinePush_FakeToggle_d05fb8c6（SharkBot假杀毒Powerful Cleaner：多空行挤出无障碍警告+故意拼错Accessiblility+假已开启开关半透明遮罩教学+伪Google证书）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: d05fb8c6899c96d1519e46eaea848ead6a17c7ddd0e20228e83c1aa9f264011d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SharkBot__d05fb8c689.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__d05fb8c689"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SharkBot_PowerfulCleaner_BlankLinePush_FakeToggle_d05fb8c6（SharkBot假杀毒Powerful Cleaner：多空行挤出无障碍警告+故意拼错Accessiblility+假已开启开关半透明遮罩教学+伪Google证书）

> **一句话画像**：`SharkBot` 假杀毒清理实样 `Powerful Cleaner, Antivirus`（`SDK 30`，32 项权限，伪造 `O=Google Inc.` 证书）：以“执行恶意软件扫描”为由弹出无取消键原生对话框，跳转系统无障碍设置页同时压入**带静态“已开启”假开关与指手图标的半透明教学遮罩**，且在 `android:description` 中插入多处空行将真实风险提示挤出可视区，并故意拼错 **`Accessiblility`、`warinings`** 规避关键词审计。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d05fb8c6899c96d1519e46eaea848ead6a17c7ddd0e20228e83c1aa9f264011d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SharkBot` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2022` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.pagnotto28.sellsourcecode.supercleaner` / `Powerful Cleaner, Antivirus` / `SDK 30` |
| 权限数 / 无障碍 / 设备管理 / VPN | `32` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, notif_listener_jump` |
| 本地 APK 实体路径 | [SharkBot__d05fb8c689.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SharkBot__d05fb8c689.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SharkBot__d05fb8c689.apk`) |
| 本地 UTG/静态审计目录 | [SharkBot__d05fb8c689](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__d05fb8c689) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__d05fb8c689/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |

## 2. 实际攻击手法与静态逆向实证

- **空行挤出 + 拼写变异 + 品牌漂移三重文本对抗**：`strings.xml` 在 `Tap on top right use to Accessiblility service.` 后插入两段空行把真实用途挤出弹窗视口，正文还将自身误称为 `Clean master` 暴露模板复用痕迹。
- **设置页假开关叠加教学**：点击弹窗后并发拉起系统无障碍页与半透明指导遮罩，显著放大普通用户的误授权转化率；同族 `Antivirus Y5`（`917d7a3d`）完整复现相同伪造 `Google Inc.` 证书与 `
 
` 挤出模板。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_settings_overlay_coaching, android_notification_listener`
  - 诱导/胁迫机制：`non_cancelable_malware_scan_dialog, fake_enabled_toggle_hand_pointer_overlay`
  - 规避与对抗特征：`multi_blank_line_description_viewport_pushdown, deliberate_typos_accessiblility_warinings, forged_google_inc_self_signed_cert, clean_master_brand_drift`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出伪造 `O=Google Inc.` 自签证书、无障碍描述连续换行挤出异常以及 `Accessiblility` 模糊编辑距离变形词。
  - **HSDR（高敏行为识别）**：拦截无障碍获权后按云控脚本执行 `findAccessibilityNodeInfosByViewId` 与 `performGlobalAction` 自动转账。
  - **page-tagger / 3B-Agent**：在系统设置前景检测到第三方半透明“假开关+手指引导”遮罩时立刻告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,154,616 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d05fb8c6899c96d1519e46eaea848ead6a17c7ddd0e20228e83c1aa9f264011d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SharkBot__d05fb8c689.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,154,616 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,154,616 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
