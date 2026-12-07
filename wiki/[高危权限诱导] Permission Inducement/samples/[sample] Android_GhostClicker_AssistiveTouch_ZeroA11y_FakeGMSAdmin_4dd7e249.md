---
title: "[sample] Android_GhostClicker_AssistiveTouch_ZeroA11y_FakeGMSAdmin_4dd7e249（GhostClicker免无障碍实样Assistive Touch：冷启动悬浮窗无限逼权循环+双设备管理器寄生伪包com.google.android.gms.logs）"
category: 高危权限诱导
platform: Android
family: GhostClicker
sha256: 4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GhostClicker__4dd7e249e5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GhostClicker__4dd7e249e5"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android_overlay_window", "device_admin_abuse"]
coercion_mechanisms: ["assistive_touch_disguise", "permission_loop"]
evasion_techniques: ["zero_a11y_declaration", "fake_gms_component"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_GhostClicker_AssistiveTouch_ZeroA11y_FakeGMSAdmin_4dd7e249（GhostClicker免无障碍实样Assistive Touch：冷启动悬浮窗无限逼权循环+双设备管理器寄生伪包com.google.android.gms.logs）

> **一句话画像**：`GhostClicker` **零无障碍变体**实样 `Assistive Touch`（`dto.assistivetouch.touch`，21 项权限，`a11y=0`、`admin=2`）：Manifest **彻底不声明无障碍服务**，转而在冷启动对 `SYSTEM_ALERT_WINDOW` 悬浮窗权限实施**拒绝即无限重跳的死循环逼权**，并将 **2 枚恶意 `DeviceAdminReceiver` 寄生在仿冒 Google Play 服务的 `com.google.android.gms.logs` 命名空间下**（标签写作 `Plus Service` 并复用 AndroidX 资源键）配合加密 `DexClassLoader` 隐藏真实攻击链。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `GhostClicker` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `dto.assistivetouch.touch` / `Assistive Touch` / `SDK 23` |
| 权限数 / 无障碍 / 设备管理 / VPN | `21` 项 / `a11y=0` / `admin=2` / `vpn=0` |
| 签名证书 Subject | `Common Name: which, Organizational Unit: do, Organization: device., Country: MS` |
| DEX 高危原语命中 | `a11y_find_by_text, device_admin_lock, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地 APK 实体路径 | [GhostClicker__4dd7e249e5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__4dd7e249e5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GhostClicker__4dd7e249e5.apk`) |
| 本地 UTG/静态审计目录 | [GhostClicker__4dd7e249e5](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GhostClicker__4dd7e249e5) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GhostClicker__4dd7e249e5/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案]] |

## 2. 实际攻击手法与静态逆向实证

- **零无障碍 + 伪 GMS 双设备管理防卸载**：证实了非无障碍路线同样可借悬浮窗无限死循环 + 伪造 GMS 命名空间的设备管理器实现强控制与抗卸载，单盯无障碍权限的方案将完全漏报。
- **组件级包名寄生伪装**：外层应用包名为 `dto.assistivetouch.touch`，内部却刻意在 `com.google.android.gms.logs` 下定义敏感组件混淆人工与粗粒度扫描器研判。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_overlay_permission_refusal_loop, android_fake_gms_device_admin, android_dynamic_dex_loader`
  - 诱导/胁迫机制：`cold_start_infinite_overlay_permission_loop, fake_gms_plus_service_device_admin_camouflage`
  - 规避与对抗特征：`zero_accessibility_manifest_declaration, spoofed_com_google_android_gms_logs_component_pkg, dual_device_admin_receivers_abc_string_reuse`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出非 Google 签名 APK 内部声明 `com.google.android.gms.*` 设备管理器组件且同一应用注册 2 枚 `DeviceAdminReceiver` + `DexClassLoader`。
  - **HSDR（高敏行为识别）**：检测冷启动拒绝悬浮窗权限后的无限重跳死循环及随后触发伪 GMS `Plus Service` 设备管理激活。
  - **page-tagger / 3B-Agent**：在辅助触控工具引导授权与伪装 GMS 管理员弹窗处精准拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — password/cvv/credit_card 类字符串与 doubleclick MRAID 广告 SDK 资源混杂，实测无任何 UI 密码框，SG 不成立。
- **落盘二进制精确校验**：`SHA-256 = 4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__4dd7e249e5.apk)

**实证复核摘要**：1.77MB 单 dex 样本以悬浮窗加设备管理器实现逼权与寄生，未声明无障碍服务，按零无障碍投放类重归类；UI 密码类字符串与广告 SDK 资源混杂，实际假弹窗/覆盖层证据不足，且“动态 dex”说法与单 dex 实测不符。

**本地磁盘实测证据锚点**：
- 1,774,896 字节、单 dex，22 项清单权限含 SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN、WRITE_SETTINGS、DISABLE_KEYGUARD；a11y_and_perm_hits 无 BIND_ACCESSIBILITY_SERVICE / AccessibilityService，仅见 AccessibilityNodeInfo 字符串
- URL 实测包含 hxxps://googleads[.]g[.]doubleclick[.]net/mads/static/mad/sdk/native/mraid/v2/... 等 MRAID 广告资源，可解释部分密码/信用卡类字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 称动态 dex 加载器，实测仅 1 个 classes.dex（dex_count=1），无法核验
- ui_pwd_hits 含 password/bank/cvv 等，但 urls 含 doubleclick MRAID 广告资源，字符串很可能来自广告 SDK，需降级表述
- taxonomy 字段缺失且 platform 标注 Android/APK 非规范值
<!-- CLAUDE_AUDIT_END -->
