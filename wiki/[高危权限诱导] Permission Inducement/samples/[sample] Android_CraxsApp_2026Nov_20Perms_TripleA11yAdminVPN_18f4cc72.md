---
title: "[sample] Android_CraxsApp_2026Nov_20Perms_TripleA11yAdminVPN_18f4cc72（2026-11-18 CraxsRAT新实样：仅20权限集齐无障碍+设备管理+VPN三件套+ARSC伪装System Keyboard+10项全能DEX原语+手机号绑定诱导）"
category: 高危权限诱导
platform: Android/APK
family: CraxsRAT
sha256: 18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140
archive_sha256: 18a7fe38803996c44806036db6b66074c896ffb232618292b5c9472126dde277
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18f4cc720254371f\18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_hijack
  - android_device_admin_lock
  - android_vpn_service_hijack
  - android_mediaprojection_capture
coercion_mechanisms:
  - system_keyboard_arsc_persona_spoof
  - mobile_number_device_binding_failure_lure
evasion_techniques:
  - 150char_mega_obfuscated_a11y_classname
  - leaked_aosp_test_key_signing
  - compact_20_permissions_triple_component
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] Android_CraxsApp_2026Nov_20Perms_TripleA11yAdminVPN_18f4cc72（2026-11-18 CraxsRAT新实样：仅20权限集齐无障碍+设备管理+VPN三件套+ARSC伪装System Keyboard+10项全能DEX原语+手机号绑定诱导）

> **一句话画像**：**2026-11-18** 在野捕获的 `CraxsRAT` 精简高能实样 `ready.apk`（`red.mountains.partner`，仅 **20 项权限**，泄露 AOSP 公钥）：外层显示 `CraxsApp` 而 ARSC 资源 `app_name` 伪装成 **`System Keyboard`** 并夹带印度银行类 **`device_binding_failure_reason_mobile_number_mismatch`** 话术，20 项权限内罕见**同时挂载无障碍（150 字符超长随机类名）、设备管理与 VPN 三大高危组件**，并一次性命中 10 项全套 DEX 劫持原语（`dispatchGesture`/`performGlobalAction`/`lockNow`/`wipeData`/`KeyguardManager`/`MediaProjection`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `CraxsRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `ready.apk` / `2026-11-18` / `8,903,341` 字节 |
| 包名 / 显示名 / TargetSDK | `red.mountains.partner` / `'CraxsApp'` / `SDK 29` |
| 权限数 / 无障碍 / 设备管理 / VPN | `20` 项 / `a11y=1` / `admin=1` / `vpn=1` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, device_admin_lock, device_admin_wipe, dynamic_dex_loader, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display` |
| 本地解包实体路径 | [18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18f4cc720254371f/18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18f4cc720254371f\18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.apk`) |
| 本地加密归档包（密码 `infected`） | [18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip`) |
| 挂载主事件档案 | [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **双面人格 + 银行手机号绑定诱饵**：Manifest 与 ARSC 呈现 `CraxsApp` vs `System Keyboard` 双重身份，同时内置针对手机银行设备绑定校验失败（`mobile_number_mismatch`）的诱导字符串，同期 `2026-11-14` 变体 `blackjack.realm.sony`（`b59eb84e`）完整复现同一架构。
- **20 权限浓缩 10/10 全套控制原语**：低权限数却覆盖录屏、擦除、锁屏、手势注入、VPN 与动态 DEX 加载全套高危 API。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_vpn_service_hijack, android_mediaprojection_capture`
  - 诱导/胁迫机制：`system_keyboard_arsc_persona_spoof, mobile_number_device_binding_failure_lure`
  - 规避与对抗特征：`150char_mega_obfuscated_a11y_classname, leaked_aosp_test_key_signing, compact_20_permissions_triple_component`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「泄露 AOSP 测试密钥 + 150 字符随机无障碍类名 + `A11y/Admin/VPN` 三组件并发 + 10 项全能 DEX 原语」。
  - **HSDR（高敏行为识别）**：拦截无障碍开启后协同触发 `MediaProjection` 录屏、`VpnService` 流量劫持或 `lockNow/wipeData`。
  - **page-tagger / 3B-Agent**：针对假冒 `System Keyboard` 及“手机号设备绑定异常”弹窗实施跨上下文阻断。
