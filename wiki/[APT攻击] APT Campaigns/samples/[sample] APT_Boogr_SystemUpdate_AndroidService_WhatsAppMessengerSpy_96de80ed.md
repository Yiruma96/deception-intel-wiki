---
title: "[sample] APT_Boogr_SystemUpdate_AndroidService_WhatsAppMessengerSpy_96de80ed（定向IM间谍实样System Update：泄露AOSP密钥+中性无描述Android Service+冷启动仅推电池白名单并隐标+专职窃取WhatsApp与Messenger聊天）"
category: APT攻击
platform: Android
family: Boogr-IMSpy
sha256: 96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\boogr__96de80ed5f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\boogr__96de80ed5f"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Boogr_SystemUpdate_AndroidService_WhatsAppMessengerSpy_96de80ed（定向IM间谍实样System Update：泄露AOSP密钥+中性无描述Android Service+冷启动仅推电池白名单并隐标+专职窃取WhatsApp与Messenger聊天）

> **一句话画像**：定向即时通讯监控间谍实样 `System Update`（`com.update.system.important`，32 项权限，泄露 AOSP 公钥 `android@android.com`）：冷启动**刻意不对无障碍做任何诱导弹窗**，仅强推电池优化白名单后立刻隐藏桌面图标，而系统无障碍列表中潜伏着名为 **`Android Service`**、无 `description` 与 `settingsActivity` 的裸条目，一旦获权即专职定向抓取 **WhatsApp 与 Messenger 加密聊天界面明文回传**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android/APK` / `Boogr-IMSpy` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2021` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.update.system.important` / `System Update` / `SDK 21` |
| 权限数 / 无障碍 / 设备管理 / VPN | `32` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, a11y_window_content, keyguard_pin_check, package_installer_session, type_accessibility_overlay` |
| 本地 APK 实体路径 | [boogr__96de80ed5f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/boogr__96de80ed5f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\boogr__96de80ed5f.apk`) |
| 本地 UTG/静态审计目录 | [boogr__96de80ed5f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/boogr__96de80ed5f) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/boogr__96de80ed5f/静态审计报告.md) |
| 挂载主事件档案 | [[[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动]] |

## 2. 实际攻击手法与静态逆向实证

- **电池白名单障眼法 + 零引导潜伏无障碍**：通过只索取“看似低害的电池优化白名单”完成前台交互后即刻隐身，极大降低目标对无障碍监控模块的警觉，属于典型的定向监控（Surveillanceware）低噪声操作手法。
- **精准定向 IM 界面明文收割**：绕开 WhatsApp/Messenger 端到端加密协议，直接经无障碍节点读取（`a11y_find_by_id/text`、`a11y_window_content`）在明文渲染层收割聊天内容，并配套 `keyguard_pin_check` 与 `type_accessibility_overlay`。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_im_chat_surveillance, android_battery_whitelist_persistence`
  - 诱导/胁迫机制：`system_update_lure_plus_neutral_android_service_label, battery_whitelist_only_distraction_and_icon_hide`
  - 规避与对抗特征：`leaked_aosp_platform_test_key_signing, zero_a11y_guidance_omitted_description, targeted_whatsapp_messenger_scraping`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中泄露 AOSP 密钥 `android@android.com` + 伪系统包名 `com.update.system.important` + 桌面名 `System Update` 与无描述无障碍 `Android Service` 错配。
  - **HSDR（高敏行为识别）**：在无障碍服务跨包持续读取 WhatsApp/Messenger 聊天界面节点树并向未知服务器回传时实时熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,105,724 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/boogr__96de80ed5f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,105,724 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,105,724 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
